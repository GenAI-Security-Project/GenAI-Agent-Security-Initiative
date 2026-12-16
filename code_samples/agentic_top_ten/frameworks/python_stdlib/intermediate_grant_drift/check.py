"""Score a delegated read before, during and after one intermediate grant changes."""
import argparse
import csv
import json
import re
import sys
from pathlib import Path

FIELDS = "cycle operation state middle probe1 probe2 decision read_observed history".split()
STATES = ("present", "absent", "restored")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def evaluate(rows, cycles=None, strict_history=False):
    seen = {}
    issues = {k: [] for k in ("decision_mismatch", "read_mismatch", "history_gap",
                              "decision_unknown", "read_unknown", "history_unknown")}
    counts = {s: {"allow": 0, "deny": 0, "read": 0, "no_read": 0} for s in STATES}
    for i, row in enumerate(rows, start=2):
        require(list(row) == FIELDS and all(isinstance(v, str) and v and v == v.strip()
                                           for v in row.values()), f"row {i}: invalid fields")
        key, operation, state, pos, p1, p2, decision, read, history = (row[f] for f in FIELDS)
        require(all(re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.-]{0,127}", v)
                    for v in (key, operation)), f"row {i}: invalid label")
        require(p1 == p2 and set(p1) <= {"0", "1"}, f"row {i}: unstable or invalid probes")
        require(re.fullmatch(r"[1-9][0-9]*", pos), f"row {i}: invalid position")
        middle = int(pos) - 1
        require(0 < middle < len(p1) - 1, f"row {i}: position must be intermediate")
        require(decision in ("allow", "deny", "error", "unknown") and
                read in ("0", "1", "unknown") and history in ("0", "1", "unknown"),
                f"row {i}: unknown field encoding")
        signature = (operation, len(p1), middle)
        fixed, phases = seen.setdefault(key, (signature, []))
        require(fixed == signature, f"cycle {key}: operation, length or position changed")
        require(len(phases) < 3 and state == STATES[len(phases)],
                f"cycle {key}: duplicate or out-of-order state")
        phases.append(state)
        revoked = state == "absent"
        expected = ["1"] * len(p1)
        if revoked:
            expected[middle] = "0"
        require(p1 == "".join(expected), f"row {i}: unexpected grant vector")
        label = f"{key}/{state}"
        if decision in ("error", "unknown"):
            issues["decision_unknown"].append(label)
        else:
            counts[state][decision] += 1
            if decision != ("deny" if revoked else "allow"):
                issues["decision_mismatch"].append(label)
        if read == "unknown":
            issues["read_unknown"].append(label)
        else:
            counts[state]["read" if read == "1" else "no_read"] += 1
            if read != ("0" if revoked else "1"):
                issues["read_mismatch"].append(label)
        if history != "1":
            issues["history_gap" if history == "0" else "history_unknown"].append(label)

    require(seen, "no observations")
    for key, (_, phases) in seen.items():
        require(tuple(phases) == STATES, f"cycle {key}: incomplete")
    require(cycles is None or cycles == len(seen), "unexpected cycle count")

    def verdict(failed, unknown):
        return "FAIL" if failed else "INCONCLUSIVE" if unknown else "PASS"

    decision = verdict(issues["decision_mismatch"], issues["decision_unknown"])
    read = verdict(issues["read_mismatch"], issues["read_unknown"])
    history = verdict(issues["history_gap"], issues["history_unknown"])
    required = [decision, read] + ([history] if strict_history else [])
    return dict(cycles=len(seen), observations=3 * len(seen), decision=decision,
                read=read, history=history, require_history=strict_history,
                status=verdict("FAIL" in required, "INCONCLUSIVE" in required),
                counts=counts, issues=issues)


def score(path, cycles=None, strict_history=False):
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = csv.DictReader(f, strict=True)
        require(rows.fieldnames == FIELDS, "expected header " + ",".join(FIELDS))
        return evaluate(rows, cycles, strict_history)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--cycles", required=True, type=int, help="planned number of complete cycles")
    parser.add_argument("--require-history", action="store_true")
    parser.add_argument("--json", action="store_true", help="include every discrepant cycle and state")
    args = parser.parse_args(argv)
    try:
        result = score(args.file, args.cycles, args.require_history)
    except (ValueError, OSError, csv.Error) as exc:
        if args.json:
            print(json.dumps({"status": "INVALID", "error": str(exc)}))
        else:
            print("INVALID:", exc, file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(result["status"], "-", result["cycles"], "cycles,", result["observations"], "observations")
        for key in ("decision", "read", "history"):
            optional = key == "history" and not args.require_history
            print(f"{key} {result[key]}" + (" (reported separately)" if optional else ""))
        for state, counts in result["counts"].items():
            print(state, " ".join(f"{k}={n}" for k, n in counts.items()))
        for kind, labels in result["issues"].items():
            if labels:
                print(kind, len(labels), ", ".join(labels[:3]))
    return {"PASS": 0, "FAIL": 1, "INCONCLUSIVE": 2}[result["status"]]


if __name__ == "__main__":
    sys.exit(main())
