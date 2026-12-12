"""Cross-platform task runner (replaces the POSIX-only Makefile targets).

Usage: python scripts/tasks.py {test,demo,evaluate,tune,acceptance,fixture,check}
"""

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PY = sys.executable
DEMO = ["--snapshot", "data/demo.snapshot.json"]
V2 = "data/fixture_v2"


def sh(*args, env=None):
    print("$", " ".join(map(str, args)), flush=True)
    merged = {**os.environ, "PYTHONUTF8": "1", **(env or {})}
    subprocess.run([str(a) for a in args], cwd=ROOT, check=True, env=merged)


def test():
    tmp = ROOT / "runs" / ".pytest-tmp"
    sh(PY, "-m", "pytest", "-q", f"--basetemp={tmp}")


def demo():
    sh(
        PY,
        "-m",
        "ampwm",
        "run",
        *DEMO,
        "--task",
        "data/demo.tasks.json",
        "--id",
        "transit",
        "--config",
        "configs/default.json",
        "--out",
        "runs/demo",
    )


def evaluate():
    sh(
        PY,
        "-m",
        "ampwm",
        "evaluate",
        "--snapshot",
        f"{V2}/snapshot.json",
        "--tasks",
        f"{V2}/tasks.test.json",
        "--gold",
        f"{V2}/gold.json",
        "--config",
        "configs/fixture-v2-tuned.json",
        "--rubric",
        f"{V2}/rubric.json",
        "--out",
        "runs/experiment-v2",
    )


def tune():
    sh(
        PY,
        "-m",
        "ampwm",
        "tune",
        "--snapshot",
        f"{V2}/snapshot.json",
        "--tasks",
        f"{V2}/tasks.dev.json",
        "--gold",
        f"{V2}/gold.json",
        "--config",
        "configs/fixture-v2.json",
        "--grid",
        "configs/tuning-grid-v2.json",
        "--out",
        "runs/tuning-v2",
    )


def acceptance():
    sh(PY, "scripts/run_acceptance_demo.py")


def fixture():
    sh(PY, "scripts/build_fixture_v2.py", "--out", V2)


def check():
    sh(PY, "-m", "pip", "check")
    sh(PY, "-m", "compileall", "-q", "ampwm", "scripts")
    test()
    sh(PY, "-m", "ruff", "check", "ampwm", "scripts", "tests")
    sh(PY, "-m", "ruff", "format", "--check", "ampwm", "scripts", "tests")
    acceptance()


TASKS = {
    f.__name__: f for f in (test, demo, evaluate, tune, acceptance, fixture, check)
}

if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in TASKS:
        sys.exit(f"usage: python scripts/tasks.py {{{','.join(TASKS)}}}")
    TASKS[sys.argv[1]]()
