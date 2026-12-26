import csv
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import cli


class Kit(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.dest = self.root / "trial folder"

    def test_inventory(self):
        files, report = cli.inspect(cli.ROOT / "kit")
        self.assertEqual(len(files), 59)
        self.assertEqual(len(report["skills"]), 8)
        self.assertEqual(report["local_links"], 125)

    def test_export(self):
        cli.export(self.dest)
        self.assertEqual(cli.inspect(self.dest), cli.inspect(cli.ROOT / "kit"))
        self.assertTrue((self.dest / cli.LOG).stat().st_mode & 0o100)

    def test_no_overwrite(self):
        self.dest.mkdir()
        p = self.dest / "AGENTS.md"
        p.write_text("original")
        with self.assertRaises(FileExistsError):
            cli.export(self.dest)
        self.assertEqual(p.read_text(), "original")

    def test_missing_notice(self):
        cli.export(self.dest)
        (self.dest / "LICENSE.pstack").unlink()
        with self.assertRaises(ValueError):
            cli.inspect(self.dest)

    def test_changed_instructions(self):
        cli.export(self.dest)
        (self.dest / "AGENTS.md").write_text("changed")
        with self.assertRaises(ValueError):
            cli.inspect(self.dest)

    def test_extra_file(self):
        cli.export(self.dest)
        (self.dest / ".env").write_text("synthetic")
        with self.assertRaises(ValueError):
            cli.inspect(self.dest)

    def test_symlink(self):
        cli.export(self.dest)
        (self.dest / "alias").symlink_to("README.md")
        with self.assertRaises(ValueError):
            cli.inspect(self.dest)

    def test_scripted_replay(self):
        r = cli.replay()
        self.assertFalse(r["model_called"])
        self.assertEqual([row["phase"] for row in r["decisions"]], ["plan", "change", "verify"])

    def test_log_rows(self):
        log = self.root / "rows.tsv"
        for i in range(2):
            subprocess.run(["bash", cli.ROOT / "kit" / cli.LOG, log, "step", "A\tB", "A\nB",
                            "record", "done"], check=True)
        with log.open(encoding="utf-8") as f:
            rows = list(csv.reader(f, delimiter="\t"))
        self.assertEqual(len(rows), 3)
        self.assertTrue(all(len(row) == 6 for row in rows))
        self.assertEqual(rows[-1][2:4], ["A B","A B"])
