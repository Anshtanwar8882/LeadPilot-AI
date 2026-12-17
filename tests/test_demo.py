"""Smoke-test the isolated demo with a new working directory."""

import shutil
import subprocess
import sys
from pathlib import Path

from scripts.demo import prepare


def test_demo_roles(tmp_path):
    root = Path(__file__).resolve().parents[1]
    for pattern in ("*.py", "*.css"):
        for file in root.glob(pattern):
            shutil.copy2(file, tmp_path)
    for folder in ("scripts", "prompts", "docs", "evaluation", "data", ".streamlit"):
        shutil.copytree(root / folder, tmp_path / folder)
    demo, env = prepare(tmp_path)
    subprocess.run(
        [
            sys.executable,
            "-c",
            """
from streamlit.testing.v1 import AppTest
from pathlib import Path
from crm import db
import access as auth
assert db().execute("select count(*) from leads").fetchone()[0]==48
app=AppTest.from_file(str(Path("dashboard.py").resolve()),default_timeout=45).run()
for role in auth.ROLES:
    app.button(key="quick_"+role).click().run()
    assert not app.exception
    assert len(app.sidebar.radio[0].options)==len(auth.PAGES[role])
""",
        ],
        env=env,
        cwd=demo,
        check=True,
    )
    assert not (tmp_path / "pilot.db").exists()
