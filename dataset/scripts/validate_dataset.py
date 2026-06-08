import json
import sys
from collections import Counter
from pathlib import Path


REQUIRED_KEYS = {"instruction", "input", "output", "source_type", "task_type", "risk_level"}
EXPECTED_RATIO = {
    "rule_generated": 0.70,
    "public_credit": 0.20,
    "financial_text": 0.10,
}


def load_json(path: Path):
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def validate_file(path: Path) -> list[str]:
    rows = load_json(path)
    errors: list[str] = []

    if not isinstance(rows, list) or not rows:
        return [f"{path} must be a non-empty JSON array"]

    for index, row in enumerate(rows):
        missing = REQUIRED_KEYS - set(row)
        if missing:
            errors.append(f"{path}:{index} missing keys: {sorted(missing)}")
        for key in REQUIRED_KEYS:
            if key in row and not str(row[key]).strip():
                errors.append(f"{path}:{index} has empty {key}")

    counts = Counter(row.get("source_type") for row in rows)
    total = len(rows)
    for source_type, expected in EXPECTED_RATIO.items():
        actual = counts[source_type] / total
        if abs(actual - expected) > 0.001:
            errors.append(
                f"{path} source_type ratio mismatch for {source_type}: "
                f"actual={actual:.2f}, expected={expected:.2f}"
            )

    return errors


def main() -> int:
    base_dir = Path(__file__).resolve().parents[1] / "datasets"
    paths = [base_dir / "train.json", base_dir / "eval.json"]
    errors: list[str] = []
    for path in paths:
        if not path.exists():
            errors.append(f"missing {path}")
            continue
        errors.extend(validate_file(path))

    if errors:
        print("\n".join(errors))
        return 1

    print("dataset validation passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
