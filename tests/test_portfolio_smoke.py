"""Offline checks only. No API credentials, ML models or external requests."""
import ast
import os
from pathlib import Path
import sqlite3
import tempfile
import unittest

from setup_db import init_db

ROOT = Path(__file__).resolve().parents[1]


class PortfolioSmokeTests(unittest.TestCase):
    def test_python_source_compiles(self):
        paths = sorted(ROOT.glob("*.py")) + sorted((ROOT / "old").glob("*.py"))
        self.assertTrue(paths)
        for path in paths:
            with self.subTest(path=path.name):
                compile(path.read_text(encoding="utf-8-sig"), str(path), "exec")

    def test_dynamic_mood_routes(self):
        expected = "/final_mood/" + chr(60) + "mood" + chr(62)
        for name in ("app.py", "full1.py"):
            tree = ast.parse((ROOT / name).read_text(encoding="utf-8-sig"))
            routes = {
                node.args[0].value
                for node in ast.walk(tree)
                if isinstance(node, ast.Call)
                and isinstance(node.func, ast.Attribute)
                and node.func.attr == "route"
                and node.args
                and isinstance(node.args[0], ast.Constant)
            }
            self.assertIn(expected, routes, name)

    def test_sqlite_schema_is_reproducible(self):
        old_cwd = Path.cwd()
        with tempfile.TemporaryDirectory() as tmp:
            try:
                os.chdir(tmp)
                init_db()
                init_db()
                with sqlite3.connect("music_project.db") as db:
                    tables = {
                        row[0] for row in db.execute(
                            "SELECT name FROM sqlite_master WHERE type='table'"
                        )
                    }
                    self.assertTrue({"users", "feedback"}.issubset(tables))
                    db.execute(
                        "INSERT INTO users(username, phone, password) VALUES(?, ?, ?)",
                        ("test-user", None, "synthetic-hash-placeholder"),
                    )
                    user_id = db.execute("SELECT id FROM users").fetchone()[0]
                    db.execute(
                        "INSERT INTO feedback(song_name,user_id,emotion,feedback) VALUES(?,?,?,?)",
                        ("test-song", user_id, "happy", "liked"),
                    )
                    self.assertEqual(db.execute("SELECT COUNT(*) FROM feedback").fetchone()[0], 1)
            finally:
                os.chdir(old_cwd)


if __name__ == "__main__":
    unittest.main()
