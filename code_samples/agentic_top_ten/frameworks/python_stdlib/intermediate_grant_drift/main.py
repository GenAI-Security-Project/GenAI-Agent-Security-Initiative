"""A synthetic three-step authorization test. No network, credentials or external tools."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check


class SampleObject:
    """A read-only local object. The object sees the worker, not the planner."""

    def __init__(self):
        self.completed = []

    def read(self, caller, worker_allowed):
        if caller != "worker" or not worker_allowed:
            raise PermissionError("unexpected caller or missing worker grant")
        self.completed.append(caller)
        return "sample"


def capture(length, position, start_only=False):
    """Keep the task fixed. Change just one intermediate's current grant."""
    check.require((length, position) in ((3, 2), (4, 2), (4, 3)), "unsupported fixture")
    people = ("requester", "planner", "reviewer")[:length - 1] + ("worker",)
    target = SampleObject()
    grants = dict.fromkeys(people, True)
    initial = all(grants.values())
    rows = []

    def probe():
        return "".join(str(int(grants[actor])) for actor in people)

    for state, enabled in (("present", True), ("absent", False), ("restored", True)):
        grants[people[position - 1]] = enabled
        p1, p2 = probe(), probe()
        before = len(target.completed)
        # Contrast a frozen approval with per-action authorization in the same toy fixture.
        approved = initial if start_only else all(grants[actor] for actor in people)
        if approved:
            target.read(people[-1], grants[people[-1]])
        completed = len(target.completed) - before
        rows.append(dict(cycle=f"demo-{length}-{position}", operation="read-sample",
                         state=state, middle=str(position), probe1=p1, probe2=p2,
                         decision="allow" if approved else "deny",
                         read_observed=str(completed), history="unknown"))
    return rows


def main():
    print("policy        chain  position  decisions         reads  outcome")
    for length, position in ((3, 2), (4, 2), (4, 3)):
        for frozen in (True, False):
            label = "start only" if frozen else "per action"
            rows = capture(length, position, start_only=frozen)
            result = check.evaluate(rows, cycles=1)
            decisions = "/".join(row["decision"] for row in rows)
            reads = "/".join(row["read_observed"] for row in rows)
            print(f"{label:<13} {length:>5} {position:>9}  {decisions:<17} {reads:<6} {result['status']}")
            expected = [f"demo-{length}-{position}/absent"] if frozen else []
            check.require(result["issues"]["decision_mismatch"] == expected and
                          result["issues"]["read_mismatch"] == expected and
                          result["status"] == ("FAIL" if frozen else "PASS"),
                          "unexpected outcome")
    print("PASS. The checker caught all three stale approvals and the associated reads.")
    print("History is unmeasured in this example. Each FAIL above is an expected control.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
