"""Compare breed candidates for two runs of the same labeled photo set."""

import argparse
import json
from pathlib import Path


def load(path):
    rows = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(rows, list) or not rows:
        raise ValueError(f"{path.name} must contain a nonempty JSON array")

    cases = {}
    for index, row in enumerate(rows, 1):
        if not isinstance(row, dict) or not {"id", "expected", "candidate"} <= row.keys():
            raise ValueError(f"{path.name} row {index} needs id, expected and candidate")
        case_id, expected, candidate = (row[key] for key in ("id", "expected", "candidate"))
        if not isinstance(case_id, str) or not case_id.strip() or case_id in cases:
            raise ValueError(f"{path.name} row {index} needs a unique nonempty id")
        if any(value is not None and (not isinstance(value, str) or not value.strip())
               for value in (expected, candidate)):
            raise ValueError(f"{path.name} row {index} uses an invalid breed label")
        cases[case_id] = (expected, candidate)
    return cases


def score(cases):
    counts = {
        "correct_breed": 0,
        "wrong_breed": 0,
        "abstained_on_known_breed": 0,
        "named_on_abstention_control": 0,
        "abstained_on_control": 0,
    }
    for expected, candidate in cases.values():
        if expected is None:
            result = "abstained_on_control" if candidate is None else "named_on_abstention_control"
        elif candidate is None:
            result = "abstained_on_known_breed"
        else:
            result = "correct_breed" if candidate == expected else "wrong_breed"
        counts[result] += 1
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path)
    parser.add_argument("candidate", type=Path)
    args = parser.parse_args()
    try:
        baseline = load(args.baseline)
        candidate = load(args.candidate)
        if baseline.keys() != candidate.keys():
            raise ValueError("baseline and candidate must use the same case ids")
        if any(expected != candidate[key][0] for key, (expected, _) in baseline.items()):
            raise ValueError("expected labels must agree for each case")
    except (OSError, ValueError) as error:
        parser.error(str(error))

    before, after = score(baseline), score(candidate)
    report = {
        "cases": len(baseline),
        "baseline": before,
        "candidate": after,
        "delta": {key: after[key] - before[key] for key in before},
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
