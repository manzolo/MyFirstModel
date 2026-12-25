"""Prove the tests notice a broken lesson.

For every mutant: copy lessons/ to a temporary folder, run that lesson's tests
on the untouched copy (control: must pass), then break one line and run them
again (must fail). A mutant that "fails" while its control fails too proves
nothing.

Usage: python3 tests/mutants.py
"""
import os
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# (lesson folder, text to find exactly once, replacement, what it breaks)
MUTANTS = [
    ("00-rule-by-hand", "return steps * STRIDE / 1000", "return steps * STRIDE / 100", "metres to km off by ten"),
    ("01-one-weight", "return weight * steps", "return weight + steps", "model adds instead of multiplying"),
    ("02-loss", "mistake = predict(weight, steps) - km\n        total += mistake * mistake",
     "mistake = predict(weight, steps) - km\n        total += mistake", "mistakes are not squared"),
    ("02-loss", "return total / len(data)", "return total", "sum instead of mean"),
    ("03-valley", "count = round((stop - start) / step) + 1", "count = round((stop - start) / step)", "last weight left out"),
    ("03-valley", "return values_each ** weights", "return values_each * weights", "attempts grow too slowly"),
    ("04-slope", "/ (2 * NUDGE)", "/ NUDGE", "slope twice too steep"),
    ("04-slope", "elif value < 0:", "elif value > 0:", "advice points uphill"),
    ("05-training", "weight = weight - step_size * slope(weight)", "weight = weight + step_size * slope(weight)", "moves uphill"),
    ("06-learning-rate", "weight = weight - lr * slope(weight)", "weight = weight - 0.01 * slope(weight)", "learning rate ignored"),
    ("06-learning-rate", "if value <= 0:", "if value < -1:", "learning rate 0 accepted"),
    ("07-bias", "return w * x + b", "return w * x", "bias left out of the model"),
    ("07-bias", "slope_b = (loss(w, b + NUDGE) - loss(w, b - NUDGE)) / (2 * NUDGE)",
     "slope_b = (loss(w + NUDGE, b) - loss(w - NUDGE, b)) / (2 * NUDGE)", "bias gets the weight's slope"),
    ("08-neuron", "total += w * x", "total += w + x", "neuron adds instead of multiplying"),
    ("08-neuron", "bias = bias - lr * slope_b", "bias = bias", "bias never learns"),
    ("09-activation", "return 1 / (1 + math.exp(-total))", "return 1 / (1 + math.exp(total))", "sigmoid upside down"),
    ("09-activation", "return activation(total) if activation else total", "return total", "activation never applied"),
    ("10-layers", "FINAL = ([10, -10], -5)", "FINAL = ([10, 10], -5)", "final neuron no longer says 'but not both'"),
    ("11-learning-layers", "total += weights[3 * hidden_count + h] * hidden[h]", "total += weights[3 * hidden_count + h] * inputs[0]",
     "final neuron reads the switches, not the hidden layer"),
    ("11-learning-layers", "return [dice.uniform(-1, 1) for _ in range(4 * hidden_count + 1)]",
     "return [0.5 for _ in range(4 * hidden_count + 1)]", "all weights start equal"),
    ("12-blame", "blame = blame * answer * (1 - answer)", "blame = blame * answer", "wrong step through the sigmoid"),
    ("12-blame", "slope_w[1] += blame * inputs[1]", "slope_w[1] += blame * inputs[0]", "second weight blamed with the first input"),
    ("13-backprop", "blame_h = blame * weights[final + h] * hidden[h] * (1 - hidden[h])",
     "blame_h = blame * hidden[h] * (1 - hidden[h])", "blame skips the joining weight"),
    ("14-workbench", '("(loss a destra + loss a sinistra) / 2 peli", lambda right, left, nudge: (right + left) / (2 * nudge)),',
     '("(loss a destra + loss a sinistra) / 2 peli", lambda right, left, nudge: (right - left) / (2 * nudge)),',
     "a wrong piece that secretly works"),
    ("13-backprop", "result[final + h] += blame * hidden[h]", "result[final + h] += blame", "final weights ignore their inputs"),
]


def tests_pass(lessons_dir, folder):
    env = dict(os.environ, MFM_LESSONS_DIR=str(lessons_dir))
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "-q", f"tests.test_lessons.Lesson{folder[:2]}"],
        cwd=ROOT, env=env, capture_output=True, text=True,
    )
    return result.returncode == 0 and "Ran 0 tests" not in result.stderr


def check(mutant):
    """Return (ok, line to print) for one mutant."""
    folder, old, new, what = mutant
    with tempfile.TemporaryDirectory() as tmp:
        copy = Path(tmp) / "lessons"
        shutil.copytree(ROOT / "lessons", copy)
        target = copy / folder / "lesson.py"
        source = target.read_text()
        if source.count(old) != 1:
            return False, f"BROKEN  {folder}: {old!r} found {source.count(old)} times, expected 1"
        if not tests_pass(copy, folder):
            return False, f"BROKEN  {folder}: the identical copy does not pass (control failed)"
        target.write_text(source.replace(old, new))
        if tests_pass(copy, folder):
            return False, f"MISSED  {folder}: {what}"
        return True, f"caught  {folder}: {what}"


def main():
    # every mutant works on its own copy, so they can run side by side
    with ThreadPoolExecutor(max_workers=min(8, os.cpu_count() or 1)) as pool:
        results = list(pool.map(check, MUTANTS))
    for _, line in results:
        print(line)
    good = sum(ok for ok, _ in results)
    print(f"{good}/{len(MUTANTS)} mutants caught")
    return 0 if good == len(MUTANTS) else 1


if __name__ == "__main__":
    sys.exit(main())
