"""Exercise the command-line report with isolated synthetic input."""
import csv
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ReportRegression(unittest.TestCase):
    def test_edge_case(self):
        with tempfile.TemporaryDirectory() as work:
            project = Path(work)
            shutil.copytree(ROOT / "src", project / "src")
            data = project / "data"
            data.mkdir()
            (data / "customers.csv").write_text("age,email\nunknown,@\n28,ok@example.com\n")
            subprocess.run([sys.executable, project / "src/validate.py"], check=True)
            with (project / "reports/issue_log.csv").open() as report:
                issues = [(row["row"], row["rule"]) for row in csv.DictReader(report)]
            self.assertCountEqual(issues, [("2", "RANGE_18_100"), ("2", "EMAIL_FORMAT")])
