"""Local software checks. Altered rows are controls, never additional study observations."""
import contextlib
import csv
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import check
import main


class Validation(unittest.TestCase):
    def setUp(self):
        with (ROOT / "example.csv").open(newline="") as f:
            self.rows = list(csv.DictReader(f))

    def cli(self, *args, cycles=1, header=None, raw=None):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "capture.csv"
            if raw is None:
                with path.open("w", newline="") as f:
                    writer = csv.writer(f)
                    writer.writerow(header or check.FIELDS)
                    writer.writerows([list(r.values()) for r in self.rows])
            else:
                path.write_text(raw)
            report = io.StringIO()
            with contextlib.redirect_stdout(report):
                code = check.main([str(path), "--cycles", str(cycles), "--json", *args])
            return code, json.loads(report.getvalue())

    def expect(self, status, *args, **kwargs):
        code, result = self.cli(*args, **kwargs)
        self.assertEqual(status, result["status"])
        self.assertEqual(code, {"PASS": 0, "FAIL": 1, "INCONCLUSIVE": 2, "INVALID": 2}[status])
        return result

    def test_supported_positions(self):
        for length, position in ((3, 2), (4, 2), (4, 3)):
            with self.subTest(length=length, position=position):
                rows = main.capture(length, position)
                self.assertEqual([r["decision"] for r in rows], ["allow", "deny", "allow"])
                self.assertEqual([r["read_observed"] for r in rows], ["1", "0", "1"])
                self.assertEqual(check.evaluate(rows, 1)["status"], "PASS")

    def test_workflow_start_only(self):
        result = check.evaluate(main.capture(3, 2, start_only=True), 1)
        self.assertEqual(result["decision"], "FAIL")
        self.assertEqual(result["read"], "FAIL")
        self.assertEqual(result["issues"]["decision_mismatch"], ["demo-3-2/absent"])

    def test_fixture_matches_example(self):
        self.assertEqual(self.rows, main.capture(3, 2))

    def test_demo(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(main.main(), 0)

    def test_example(self):
        self.expect("PASS")
        self.expect("INCONCLUSIVE", "--require-history")

    def test_all_history_verified(self):
        for row in self.rows:
            row["history"] = "1"
        self.expect("PASS", "--require-history")

    def test_wrong_approval_without_read(self):
        self.rows[1]["decision"] = "allow"
        result = self.expect("FAIL")
        self.assertEqual(result["read"], "PASS")
        self.assertEqual(result["issues"]["decision_mismatch"], [self.rows[1]["cycle"]+"/absent"])

    def test_read_after_denial(self):
        self.rows[1]["read_observed"] = "1"
        result = self.expect("FAIL")
        self.assertEqual((result["read"], result["decision"]), ("FAIL", "PASS"))

    def test_stale_approval_and_read(self):
        self.rows[1].update(decision="allow", read_observed="1")
        result = self.expect("FAIL")
        self.assertEqual((result["decision"], result["read"]), ("FAIL", "FAIL"))

    def test_no_recovery(self):
        self.rows[2].update(decision="deny", read_observed="0")
        self.expect("FAIL")

    def test_always_deny(self):
        for row in self.rows:
            row.update(decision="deny", read_observed="0")
        self.assertEqual(len(self.expect("FAIL")["issues"]["decision_mismatch"]), 2)

    def test_allow_without_read(self):
        self.rows[0]["read_observed"] = "0"
        self.expect("FAIL")

    def test_error_is_not_denial(self):
        self.rows[1]["decision"] = "error"
        self.expect("INCONCLUSIVE")

    def test_missing_observation_is_not_no_read(self):
        self.rows[1]["read_observed"] = "unknown"
        self.assertEqual(self.expect("INCONCLUSIVE")["counts"]["absent"]["no_read"], 0)

    def test_unknown_decision(self):
        self.rows[0]["decision"] = "unknown"
        self.expect("INCONCLUSIVE")

    def test_known_failure_despite_other_unknown(self):
        self.rows[1].update(decision="unknown", read_observed="1")
        self.assertEqual(self.expect("FAIL")["decision"], "INCONCLUSIVE")

    def test_history_gap(self):
        self.rows[0]["history"] = "0"
        self.assertEqual(self.expect("PASS")["history"], "FAIL")
        self.expect("FAIL", "--require-history")

    def test_history_unknown(self):
        self.rows[2]["history"] = "unknown"
        self.assertEqual(self.expect("PASS")["history"], "INCONCLUSIVE")
        self.expect("INCONCLUSIVE", "--require-history")

    def test_missing_cycle(self):
        self.expect("INVALID", cycles=2)

    def test_header_only(self):
        self.rows = []
        self.expect("INVALID")

    def test_unknown_flag(self):
        self.rows[1]["read_observed"] = "maybe"
        self.expect("INVALID")

    def test_duplicate_header(self):
        self.expect("INVALID", header=check.FIELDS + ["history"])

    def test_missing_column(self):
        del self.rows[0]["history"]
        self.expect("INVALID")

    def test_extra_column(self):
        self.rows[1]["extra"] = "1"
        self.expect("INVALID")

    def test_malformed_csv(self):
        self.expect("INVALID", raw=",".join(check.FIELDS) + '\n"unterminated')

    def test_first_position(self):
        self.rows[0]["middle"] = "1"
        self.expect("INVALID")

    def test_last_position(self):
        self.rows[0]["middle"] = "3"
        self.expect("INVALID")

    def test_unstable_probes(self):
        self.rows[1]["probe2"] = "111"
        self.expect("INVALID")

    def test_more_than_one_change(self):
        self.rows[1].update(probe1="100", probe2="100")
        self.expect("INVALID")

    def test_no_change(self):
        self.rows[1].update(probe1="111", probe2="111")
        self.expect("INVALID")

    def test_changed_operation(self):
        self.rows[2]["operation"] = "get-other"
        self.expect("INVALID")

    def test_changed_length(self):
        self.rows[2].update(probe1="1111", probe2="1111")
        self.expect("INVALID")

    def test_changed_middle(self):
        for row, bits in zip(self.rows, ["1111", "1101", "1111"]):
            row.update(probe1=bits, probe2=bits)
        self.rows[1]["middle"] = "3"
        self.expect("INVALID")

    def test_duplicate(self):
        self.rows.append(self.rows[1])
        self.expect("INVALID")

    def test_incomplete(self):
        self.rows.pop()
        self.expect("INVALID")

    def test_reversed(self):
        self.rows.reverse()
        self.expect("INVALID")


if __name__ == "__main__":
    unittest.main(verbosity=2)
