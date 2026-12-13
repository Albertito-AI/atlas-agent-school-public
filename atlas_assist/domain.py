"""Route observed difficulties in the published F01 v1.0.0 practice bank."""

LESSONS = (
    ("claims-and-evidence", "Label each premise by its source and mark the unsupported inference."),
    ("validity-and-countermodels", "Find a model satisfying the premises and falsifying the conclusion."),
    ("conditionals-and-scope", "Test whether reversing the implication changes the answer."),
    ("quantifiers-and-coverage", "Name the domain and construct a missed witness or counterexample."),
    ("uncertainty-and-causation", "Recompute the denominator and vary one background assumption."),
    ("sources-and-authority", "Separate what the record reports from what it authorises."),
    ("criticism-and-repair", "Preserve the failed case and test the proposed repair on a near miss."),
    ("integrated-reports", "Link the conclusion and each proposed action to distinct evidence."),
)
# Source: curriculum/foundation-01/practice.json (five items per unit).
CRITICAL = {1, 5, 8, 9, 10, 11, 15, 16, 19, 23, 26, 27, 28, 30, 32, 33, 35, 36, 37, 38}
DESCRIPTION = (
    "Plan the next F01 practice exercise from unresolved public item IDs "
    "and the number of unsuccessful fresh remediation rounds for each item."
)
_ITEM = {
    "type": "object", "additionalProperties": False, "required": ["id", "rounds"],
    "properties": {
        "id": {"type": "string", "enum": [f"F01-{i:02}" for i in range(1, 41)]},
        "rounds": {"type": "integer", "minimum": 0, "maximum": 100},
    },
}
SCHEMA = {
    "type": "object", "additionalProperties": False, "required": ["unresolved"],
    "properties": {"unresolved": {"type": "array", "items": _ITEM, "maxItems": 40}},
}
EXAMPLE = {"unresolved": [{"id": "F01-07", "rounds": 0}, {"id": "F01-26", "rounds": 1}]}


def analyse(data: dict) -> dict:
    plan = []
    seen = set()
    for record in data["unresolved"]:
        item = record["id"]
        if item in seen:
            raise ValueError("Supply one current record per unresolved item.")
        seen.add(item)
        number = int(item[-2:])
        unit = 1 + (number - 1) // 5
        slug, prompt = LESSONS[unit - 1]
        rounds = record["rounds"]
        if rounds >= 2:
            next_step = "Pause repeated attempts. Review the prerequisite with a teacher."
        else:
            next_step = f"Use fresh development variant {rounds + 1} and retain the earlier response."
        plan.append({"item": item, "critical_item": number in CRITICAL,
                     "unit": f"U{unit:02}",
                     "lesson": f"curriculum/foundation-01/lessons/{unit:02}-{slug}.md",
                     "next": next_step, "practice_prompt": prompt})
    # Routing heuristic only. A flagged item does not establish a critical violation.
    plan.sort(key=lambda task: (not task["critical_item"], task["item"]))
    return {
        "queue": plan,
        "next": plan[0]["item"] if plan else "Check coverage of all 40 items, eight labs and four capstones.",
        "scope": "Public practice only. No grading, progression or general learning conclusion.",
    }
