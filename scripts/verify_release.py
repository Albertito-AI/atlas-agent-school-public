"""Verify this edition's manifest, curriculum counts and local Markdown links."""
from pathlib import Path
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[1]

def verify_manifest(root, manifest):
    """Validate paths and metadata before opening any declared payload."""
    if not isinstance(manifest, dict) or not isinstance(manifest.get("files"), list):
        return ["Release manifest must contain a files array"]
    if not manifest["files"]:
        return ["Release manifest files array must not be empty"]
    failures = []
    recorded = set()
    for entry in manifest["files"]:
        if not isinstance(entry, dict):
            failures.append("Release manifest entries must be objects")
            continue
        name = entry.get("path")
        if (not isinstance(name, str) or not name or "\\" in name or ":" in name
                or any(ord(char) < 32 or ord(char) == 127 for char in name)
                or any(part in ("", ".", "..", ".git") for part in name.split("/"))
                or name == "PROVENANCE.json"):
            failures.append(f"Unsafe manifest path: {name!r}")
            continue
        if name in recorded:
            failures.append("Duplicate path in the release manifest: " + name)
        recorded.add(name)
        if type(entry.get("bytes")) is not int or entry["bytes"] < 0:
            failures.append("Invalid byte count: " + name)
        if not isinstance(entry.get("sha256"), str) or not re.fullmatch(r"[0-9a-f]{64}", entry["sha256"]):
            failures.append("Invalid SHA-256 digest: " + name)
        candidate = root
        for part in name.split("/"):
            candidate = candidate / part
            if candidate.is_symlink():
                failures.append("Symlink in manifest path: " + name)
                break
    if failures:
        return failures

    actual = set()
    for path in root.rglob("*"):
        relative = path.relative_to(root)
        if ".git" in relative.parts or "__pycache__" in relative.parts:
            continue
        if path.is_symlink():
            failures.append("Symlink in release tree: " + relative.as_posix())
        elif path.is_file() and path != root / "PROVENANCE.json" and path.suffix not in (".pyc", ".pyo"):
            actual.add(relative.as_posix())
    if actual != recorded:
        failures.append(f"Manifest file-set mismatch: unrecorded={sorted(actual-recorded)}, missing={sorted(recorded-actual)}")
    if failures:
        return failures

    for entry in manifest["files"]:
        path = root / entry["path"]
        payload = path.read_bytes()
        if entry["bytes"] != len(payload):
            failures.append(f"Byte count mismatch: {entry['path']} (measured {len(payload)})")
        if hashlib.sha256(payload).hexdigest() != entry["sha256"]:
            failures.append("Hash mismatch: " + entry["path"])
    return failures

def main():
    provenance = ROOT / "PROVENANCE.json"
    if provenance.is_symlink():
        raise SystemExit("Release manifest must not be a symlink")
    try:
        manifest = json.loads(provenance.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise SystemExit("Cannot read release manifest: " + str(exc)) from exc
    failures = verify_manifest(ROOT, manifest)
    if failures:
        raise SystemExit("\n".join(failures))
    base = ROOT / "curriculum/foundation-01"
    for name, key, expected in [("practice.json", "items", 40), ("labs.json", "labs", 8), ("capstones.json", "capstones", 4)]:
        rows = json.loads((base / name).read_text())[key]
        if len(rows) != expected or len({row["id"] for row in rows}) != expected:
            failures.append("Count or identifier mismatch: " + name)
    if len(list((base / "lessons").glob("*.md"))) != 8:
        failures.append("Expected eight lesson files")
    for entry in manifest["files"]:
        path = ROOT / entry["path"]
        if path.suffix != ".md":
            continue
        for target in re.findall(r"\]\(([^)]+)\)", path.read_text()):
            if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("#"):
                continue
            target = target.split("#", 1)[0]
            if target and not (path.parent / target).exists():
                failures.append(f"Missing local link in {path.relative_to(ROOT)}: {target}")
    if failures:
        raise SystemExit("\n".join(failures))
    print(f"Verified {len(manifest['files'])} file hashes; eight lessons, forty practice items, eight laboratories and four capstones; local Markdown links resolve.")

if __name__ == "__main__":
    main()
