import json
from pathlib import Path
expected=json.loads(Path("evidence/summary.json").read_text(encoding="utf-8"))
actual=json.loads(Path("outputs/summary.json").read_text(encoding="utf-8"))
assert actual==expected, "Aggregate differences; inspect inputs and environment"
print("PASS: aggregate results reproduce archived evidence")
