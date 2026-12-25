"""Prove the tests notice a broken lesson.

For every mutant: copy lessons/ to a temporary folder, run the tests on the
untouched copy (control: must pass), then break one line and run them again
(must fail). A mutant that "fails" while its control fails too proves nothing.

Usage: python3 tests/mutants.py
"""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# (lesson folder, text to find exactly once, replacement, what it breaks)
MUTANTS = [
    ("00-one-weight", "return w * x", "return w + x", "model adds instead of multiplying"),
    ("01-loss", "total += error * error", "total += error", "errors are not squared"),
    ("01-loss", "return total / len(data)", "return total", "sum instead of mean"),
    ("02-slope", "/ (2 * eps)", "/ eps", "slope twice too steep"),
    ("02-slope", "elif s < 0:", "elif s > 0:", "advice points uphill"),
    ("03-training", "w = w - lr * slope(w)", "w = w + lr * slope(w)", "steps uphill"),
    ("03-training", "if value <= 0:", "if value < -1:", "learning rate 0 accepted"),
]


def tests_pass(lessons_dir):
    env = dict(os.environ, MFM_LESSONS_DIR=str(lessons_dir))
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "-q", "tests.test_lessons"],
        cwd=ROOT, env=env, capture_output=True, text=True,
    )
    return result.returncode == 0


def main():
    failures = 0
    for folder, old, new, what in MUTANTS:
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp) / "lessons"
            shutil.copytree(ROOT / "lessons", copy)
            target = copy / folder / "lesson.py"
            source = target.read_text()

            if source.count(old) != 1:
                print(f"BROKEN  {folder}: {old!r} found {source.count(old)} times, expected 1")
                failures += 1
                continue
            if not tests_pass(copy):
                print(f"BROKEN  {folder}: the identical copy does not pass (control failed)")
                failures += 1
                continue

            target.write_text(source.replace(old, new))
            if tests_pass(copy):
                print(f"MISSED  {folder}: {what}")
                failures += 1
            else:
                print(f"caught  {folder}: {what}")

    print(f"{len(MUTANTS) - failures}/{len(MUTANTS)} mutants caught")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
