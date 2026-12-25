"""Known input -> expected output, for every lesson file.

Each lesson is a self-contained file, so each one is loaded and checked on its
own. MFM_LESSONS_DIR points the tests at another copy of lessons/ (used by
tests/mutants.py to prove these checks notice a broken lesson).
"""
import contextlib
import importlib.util
import io
import os
import re
import unittest
from pathlib import Path

LESSONS = Path(os.environ.get("MFM_LESSONS_DIR", Path(__file__).resolve().parent.parent / "lessons"))

# Best weight worked out by hand: sum(x*y) / sum(x*x) = 90.6 / 120.
BEST_W = 0.755


def load(folder):
    path = LESSONS / folder / "lesson.py"
    spec = importlib.util.spec_from_file_location(f"lesson_{folder[:2]}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_main(module, argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        module.main(argv)
    return out.getvalue()


class Lesson00(unittest.TestCase):
    def setUp(self):
        self.m = load("00-one-weight")

    def test_predict_by_hand(self):
        self.assertAlmostEqual(self.m.predict(0.5, 4), 2.0)
        self.assertAlmostEqual(self.m.predict(0.75, 8), 6.0)

    def test_output_shows_every_walk(self):
        text = run_main(self.m, ["--w", "0.5"])
        self.assertIn("2 thousand steps -> model 1.00 km, truth 1.50 km, off by -0.50", text)
        self.assertEqual(text.count("thousand steps"), 4)

    def test_rejects_a_weight_that_is_not_a_number(self):
        with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()) as err:
            self.m.main(["--w", "abc"])
        self.assertIn("invalid float value", err.getvalue())


class Lesson01(unittest.TestCase):
    def setUp(self):
        self.m = load("01-loss")

    def test_loss_by_hand(self):
        # errors at w=0.5: -0.5 -1.1 -1.4 -2.1 -> squares 0.25 1.21 1.96 4.41 -> mean 1.9575
        self.assertAlmostEqual(self.m.loss(0.5), 1.9575)

    def test_loss_is_zero_on_perfect_data(self):
        self.assertAlmostEqual(self.m.loss(0.5, [(2, 1.0), (4, 2.0)]), 0.0)

    def test_loss_is_never_negative_and_smallest_at_best_weight(self):
        best = self.m.loss(BEST_W)
        for w in (0.0, 0.5, 0.7, 0.8, 1.0, 1.5):
            self.assertGreater(self.m.loss(w), best)
        self.assertGreater(best, 0)

    def test_scan_covers_the_valley(self):
        rows = self.m.scan()
        self.assertEqual(len(rows), 16)
        self.assertEqual(rows[0][0], 0.0)
        self.assertEqual(rows[-1][0], 1.5)
        lowest = min(rows, key=lambda row: row[1])
        self.assertEqual(lowest[0], 0.8)


class Lesson02(unittest.TestCase):
    def setUp(self):
        self.m = load("02-slope")

    def test_slope_matches_the_formula(self):
        # exact slope of the mean squared error: 2 * mean((w*x - y) * x) = 60*w - 45.3
        for w in (0.0, 0.5, 1.0):
            self.assertAlmostEqual(self.m.slope(w), 60 * w - 45.3, places=6)

    def test_slope_is_flat_at_best_weight(self):
        self.assertAlmostEqual(self.m.slope(BEST_W), 0.0, places=6)

    def test_advice_follows_the_sign(self):
        self.assertIn("make w bigger", run_main(self.m, ["--w", "0.5"]))
        self.assertIn("make w smaller", run_main(self.m, ["--w", "1.0"]))
        self.assertIn("bottom of the valley", run_main(self.m, ["--w", "0.755"]))


class Lesson03(unittest.TestCase):
    def setUp(self):
        self.m = load("03-training")

    def test_first_step_by_hand(self):
        # slope at w=0 is -45.3, so one step with lr 0.01 lands on 0.453
        history = self.m.train(0.0, 0.01, 1)
        self.assertEqual(len(history), 2)
        self.assertAlmostEqual(history[1][1], 0.453, places=6)

    def test_training_finds_the_best_weight(self):
        step, w, value = self.m.train(0.0, 0.01, 50)[-1]
        self.assertEqual(step, 50)
        self.assertAlmostEqual(w, BEST_W, places=6)
        self.assertAlmostEqual(value, self.m.loss(BEST_W), places=6)

    def test_loss_goes_down_at_every_step(self):
        values = [value for _, _, value in self.m.train(0.0, 0.01, 10)]
        self.assertEqual(values, sorted(values, reverse=True))

    def test_too_big_a_learning_rate_blows_up(self):
        values = [value for _, _, value in self.m.train(0.0, 0.04, 10)]
        self.assertGreater(values[-1], values[0])

    def test_exploding_training_does_not_crash(self):
        # 2000 steps at lr 0.04 reach absurd numbers: the run must end, not raise
        history = self.m.train(0.0, 0.04, 2000)
        self.assertEqual(len(history), 2001)
        self.assertGreater(history[-1][2], 1e20)

    def test_rejects_bad_arguments(self):
        for argv, message in (
            (["--lr", "0"], "must be greater than 0"),
            (["--lr", "-0.1"], "must be greater than 0"),
            (["--steps", "-3"], "cannot be negative"),
            (["--steps", "2.5"], "invalid whole_number value"),
        ):
            with self.subTest(argv=argv):
                with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()) as err:
                    self.m.main(argv)
                self.assertIn(message, err.getvalue())


class Pages(unittest.TestCase):
    """The "Atteso" box under a command must show what that command really prints."""

    STEP = re.compile(
        r"```\npython3 lessons/(?P<folder>[\w-]+)/lesson\.py(?P<args>[^\n]*)\n```\n+"
        r"<details><summary>[^\n]*</summary>\n+```\n(?P<expected>.*?)\n```", re.S)

    def test_expected_boxes_match_real_output(self):
        checked = 0
        for page in sorted(LESSONS.glob("*/README.md")):
            for step in self.STEP.finditer(page.read_text()):
                self.assertEqual(step["folder"], page.parent.name)
                real = run_main(load(step["folder"]), step["args"].split()).rstrip("\n").split("\n")
                shown = step["expected"].split("\n")
                if "  ..." in shown:  # a long output shown as its first and last lines
                    cut = shown.index("  ...")
                    head, tail = shown[:cut], shown[cut + 1:]
                    real = real[:len(head)] + real[len(real) - len(tail):]
                    shown = head + tail
                with self.subTest(page=page.parent.name, args=step["args"].strip()):
                    self.assertEqual([line.rstrip() for line in shown], [line.rstrip() for line in real])
                checked += 1
        self.assertGreaterEqual(checked, 13)


if __name__ == "__main__":
    unittest.main()
