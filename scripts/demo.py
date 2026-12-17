"""Start the isolated, fictional role-switching demo."""

import os
import shutil
import subprocess
import sys
from pathlib import Path


def prepare(root):
    demo = root / "runtime" / "workspace"
    demo.parent.mkdir(exist_ok=True, mode=0o700)
    demo.mkdir(exist_ok=True)
    for pattern in ("*.py", "*.css", "model.gguf"):
        for p in root.glob(pattern):
            shutil.copy2(p, demo / p.name)
    for name in ("scripts", "prompts", "docs", "evaluation", "data", ".streamlit"):
        shutil.copytree(
            root / name,
            demo / name,
            dirs_exist_ok=True,
            ignore=shutil.ignore_patterns("__pycache__"),
        )
    env = dict(os.environ, CRM_DB="demo.db", LEADPILOT_DEMO="1")
    env.pop("GEMINI_API_KEY", None)
    env["PYTHON_DOTENV_DISABLED"] = "1"
    if not (demo / "demo.db").exists():
        subprocess.run(
            [sys.executable, "-m", "scripts.demo_month"], cwd=demo, env=env, check=True
        )
    return demo, env


def main():
    demo, env = prepare(Path(__file__).resolve().parents[1])
    subprocess.run(
        [
            sys.executable,
            "-m",
            "streamlit",
            "run",
            "dashboard.py",
            "--server.address=127.0.0.1",
            "--server.port=" + os.getenv("LEADPILOT_DEMO_PORT", "8502"),
            "--server.headless=true",
            "--browser.gatherUsageStats=false",
        ],
        cwd=demo,
        env=env,
        check=True,
    )


if __name__ == "__main__":
    main()
