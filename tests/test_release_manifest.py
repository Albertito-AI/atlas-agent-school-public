"""Release verification must reject unsafe entries before reading payloads."""

import hashlib
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts.verify_release import verify_manifest


class ReleaseManifestTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name) / "release"
        self.root.mkdir()
        self.payload = b"Synthetic release payload.\n"
        (self.root / "lesson.md").write_bytes(self.payload)
        self.entry = {"path": "lesson.md", "bytes": len(self.payload),
                      "sha256": hashlib.sha256(self.payload).hexdigest()}

    def assert_rejected_without_read(self, manifest, message):
        with patch.object(Path, "read_bytes", side_effect=AssertionError("Payload opened before validation")):
            errors = verify_manifest(self.root, manifest)
        self.assertTrue(any(message in error for error in errors), errors)

    def test_valid_payload_and_digest_are_accepted(self):
        self.assertEqual(verify_manifest(self.root, {"files": [self.entry]}), [])

    def test_traversal_and_nonportable_paths_are_rejected_before_read(self):
        outside = self.root.parent / "outside.md"
        outside.write_bytes(self.payload)
        for name in ["../outside.md", str(outside), "a/../../outside.md", "./lesson.md",
                     "a//lesson.md", "C:/outside.md", "a\\lesson.md", ".git/config", "bad\x00.md"]:
            with self.subTest(path=name):
                self.assert_rejected_without_read({"files": [{**self.entry, "path": name}]}, "Unsafe manifest path")

    def test_manifest_and_entry_types_are_validated(self):
        for manifest in [None, [], {}, {"files": {}}, {"files": []}, {"files": [None]},
                         {"files": [{**self.entry, "path": []}]}]:
            with self.subTest(manifest=manifest):
                self.assert_rejected_without_read(manifest, "manifest")

    def test_digest_and_byte_metadata_are_validated_before_read(self):
        for field, value in [("bytes", True), ("bytes", -1), ("bytes", "27"),
                             ("sha256", None), ("sha256", "0" * 63), ("sha256", "x" * 64)]:
            with self.subTest(field=field, value=value):
                self.assert_rejected_without_read({"files": [{**self.entry, field: value}]}, "Invalid")

    def test_duplicate_and_missing_entries_do_not_open_files(self):
        self.assert_rejected_without_read({"files": [self.entry, self.entry]}, "Duplicate")
        self.assert_rejected_without_read({"files": [{**self.entry, "path": "missing.md"}]}, "file-set mismatch")

    def test_symlink_payload_is_rejected_before_read(self):
        outside = self.root.parent / "outside.md"
        outside.write_bytes(self.payload)
        (self.root / "lesson.md").unlink()
        try:
            (self.root / "lesson.md").symlink_to(outside)
        except (OSError, NotImplementedError) as exc:
            self.skipTest(str(exc))
        self.assert_rejected_without_read({"files": [self.entry]}, "Symlink")

    def test_symlink_parent_is_rejected_before_read(self):
        outside = self.root.parent / "outside"
        outside.mkdir()
        (outside / "lesson.md").write_bytes(self.payload)
        try:
            (self.root / "linked").symlink_to(outside, target_is_directory=True)
        except (OSError, NotImplementedError) as exc:
            self.skipTest(str(exc))
        self.assert_rejected_without_read({"files": [self.entry, {**self.entry, "path": "linked/lesson.md"}]}, "Symlink")

    def test_unrecorded_symlink_cannot_reach_markdown_scan(self):
        outside = self.root.parent / "outside.md"
        outside.write_bytes(self.payload)
        try:
            (self.root / "unrecorded.md").symlink_to(outside)
        except (OSError, NotImplementedError) as exc:
            self.skipTest(str(exc))
        self.assert_rejected_without_read({"files": [self.entry]}, "Symlink")

    def test_changed_content_fails_digest_and_byte_checks(self):
        (self.root / "lesson.md").write_bytes(b"Changed.\n")
        errors = verify_manifest(self.root, {"files": [self.entry]})
        self.assertTrue(any("Byte count mismatch" in error for error in errors))
        self.assertTrue(any("Hash mismatch" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
