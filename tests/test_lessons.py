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
ENGLISH = Path(__file__).resolve().parent.parent / "en" / "lessons"

# Best weight for the walks, worked out by hand: sum(x*y) / sum(x*x) = 90.6 / 120.
BEST_W = 0.755


def load(folder, where=LESSONS):
    path = where / folder / "lesson.py"
    spec = importlib.util.spec_from_file_location(f"lesson_{folder[:2]}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_main(module, argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        try:
            module.main(argv)
        except SystemExit:
            pass
    return out.getvalue()


class Base(unittest.TestCase):
    folder = None

    def setUp(self):
        if self.folder is None:
            self.skipTest("base class")
        self.m = load(self.folder)

    def refused(self, argv, message):
        """A wrong value must stop the program with its own message."""
        err = io.StringIO()
        with self.assertRaises(SystemExit), contextlib.redirect_stderr(err):
            self.m.main(argv)
        self.assertIn(message, err.getvalue())


class Lesson00(Base):
    folder = "00-rule-by-hand"

    def test_rule_by_hand(self):
        self.assertAlmostEqual(self.m.kilometres(4000), 3.0)
        self.assertAlmostEqual(self.m.kilometres(1), 0.00075)

    def test_output(self):
        self.assertIn("10000 passi sono 7.50 km", run_main(self.m, ["--steps", "10000"]))
        self.assertEqual(run_main(self.m, ["--examples"]).count("passi  ->"), 4)

    def test_refuses_wrong_values(self):
        self.refused(["--steps", "-5"], "non può essere negativo")
        self.refused(["--steps", "tanti"], "invalid whole_number value")


class Lesson01(Base):
    folder = "01-one-weight"

    def test_predict_by_hand(self):
        self.assertAlmostEqual(self.m.predict(0.5, 4), 2.0)
        self.assertAlmostEqual(self.m.predict(0.75, 8), 6.0)

    def test_bar_follows_the_kilometres(self):
        self.assertEqual(self.m.bar(1.0), "█" * 5)
        self.assertEqual(self.m.bar(-3), "")
        self.assertEqual(len(self.m.bar(1000)), 60)

    def test_output_shows_every_walk(self):
        text = run_main(self.m, ["--weight", "0.5"])
        self.assertIn("modello   1.00 km  █████   sbaglia di -0.50", text)
        self.assertEqual(text.count("mila passi"), 4)

    def test_refuses_a_weight_that_is_not_a_number(self):
        self.refused(["--weight", "abc"], "invalid float value")


class Lesson02(Base):
    folder = "02-loss"

    def test_loss_by_hand(self):
        # mistakes at 0.5: -0.5 -1.1 -1.4 -2.1 -> squares 0.25 1.21 1.96 4.41 -> mean 1.9575
        self.assertAlmostEqual(self.m.loss(0.5), 1.9575)
        self.assertAlmostEqual(self.m.loss(0.5, [(2, 1.0), (4, 2.0)]), 0.0)

    def test_smallest_at_best_weight_and_never_zero(self):
        best = self.m.loss(BEST_W)
        for weight in (0.0, 0.5, 0.7, 0.8, 1.0, 1.5):
            self.assertGreater(self.m.loss(weight), best)
        self.assertGreater(best, 0)

    def test_output_shows_the_sum_and_the_mean(self):
        text = run_main(self.m, ["--weight", "0.5"])
        self.assertIn("7.8300", text)
        self.assertIn("1.9575", text)


class Lesson03(Base):
    folder = "03-valley"

    def test_scan(self):
        rows = self.m.scan(0.0, 1.5, 0.1)
        self.assertEqual(len(rows), 16)
        self.assertEqual((rows[0][0], rows[-1][0]), (0.0, 1.5))
        self.assertEqual(min(rows, key=lambda row: row[1])[0], 0.8)
        zoom = self.m.scan(0.75, 0.76, 0.001)
        self.assertEqual(min(zoom, key=lambda row: row[1])[0], BEST_W)

    def test_attempts(self):
        self.assertEqual(self.m.attempts(1), 16)
        self.assertEqual(self.m.attempts(3), 4096)
        self.assertIn("16 x 16 = 256", run_main(self.m, ["--how-many", "2"]))
        self.assertIn("16 x 16 x 16 = 4096", run_main(self.m, ["--how-many", "3"]))
        self.assertIn("un numero di 1205 cifre", run_main(self.m, ["--how-many", "1000"]))

    def test_output_marks_the_lowest(self):
        marked = [line for line in run_main(self.m, []).splitlines() if "il più basso" in line]
        self.assertEqual(len(marked), 1)
        self.assertIn("peso 0.8", marked[0])

    def test_refuses_wrong_values(self):
        self.refused(["--step", "0"], "deve essere maggiore di 0")
        self.refused(["--from", "1", "--to", "0.5"], "--to deve essere maggiore di --from")
        self.refused(["--step", "0.0001"], "troppe righe")
        self.refused(["--how-many", "0"], "deve essere almeno 1")


class Lesson04(Base):
    folder = "04-slope"

    def test_slope_matches_the_formula(self):
        # exact slope of the mean squared error: 2 * mean((w*x - y) * x) = 60*w - 45.3
        for weight in (0.0, 0.5, 1.0):
            self.assertAlmostEqual(self.m.slope(weight), 60 * weight - 45.3, places=6)
        self.assertAlmostEqual(self.m.slope(BEST_W), 0.0, places=6)

    def test_advice_follows_the_sign(self):
        self.assertIn("il peso deve crescere", run_main(self.m, ["--weight", "0.5"]))
        self.assertIn("il peso deve calare", run_main(self.m, ["--weight", "1.0"]))
        self.assertIn("sei sul fondo", run_main(self.m, ["--weight", "0.755"]))


class Lesson05(Base):
    folder = "05-training"

    def test_first_move_by_hand(self):
        # slope at 0 is -45.3, so one move of 0.01 lands on 0.453
        history = self.m.train(0.0, 1)
        self.assertEqual(len(history), 2)
        self.assertAlmostEqual(history[1][1], 0.453, places=6)

    def test_reaches_the_bottom_from_both_sides(self):
        for start in (0.0, 1.5):
            move, weight, value = self.m.train(start, 50)[-1]
            self.assertEqual(move, 50)
            self.assertAlmostEqual(weight, BEST_W, places=6)

    def test_loss_goes_down_at_every_move(self):
        values = [value for _, _, value in self.m.train(0.0, 10)]
        self.assertEqual(values, sorted(values, reverse=True))

    def test_refuses_wrong_values(self):
        self.refused(["--moves", "-3"], "non può essere negativo")


class Lesson06(Base):
    folder = "06-learning-rate"

    def test_same_as_lesson_05_at_the_same_rate(self):
        self.assertAlmostEqual(self.m.train(0.0, 1, 0.01)[1][1], 0.453, places=6)
        self.assertAlmostEqual(self.m.train(0.0, 50, 0.01)[-1][1], BEST_W, places=6)

    def test_three_behaviours(self):
        self.assertIn("non è ancora sul fondo", run_main(self.m, ["--lr", "0.001", "--moves", "20"]))
        self.assertIn("arrivato sul fondo", run_main(self.m, ["--lr", "0.01", "--moves", "20"]))
        self.assertIn("la loss è salita", run_main(self.m, ["--lr", "0.04", "--moves", "8"]))

    def test_exploding_training_does_not_crash(self):
        history = self.m.train(0.0, 2000, 0.04)
        self.assertEqual(len(history), 2001)
        self.assertGreater(history[-1][2], 1e20)

    def test_long_runs_are_shortened_on_screen(self):
        lines = run_main(self.m, ["--lr", "0.001", "--moves", "2000"]).splitlines()
        self.assertIn("  ...", lines)
        self.assertEqual(len(lines), 13)

    def test_refuses_wrong_values(self):
        self.refused(["--lr", "0"], "deve essere maggiore di 0")
        self.refused(["--lr", "-0.1"], "deve essere maggiore di 0")
        self.refused(["--moves", "2.5"], "invalid whole_number value")


class Lesson07(Base):
    folder = "07-bias"

    def test_predict_and_loss_by_hand(self):
        self.assertAlmostEqual(self.m.predict(7, 3, 5), 38)
        self.assertAlmostEqual(self.m.loss(7, 3), 0.0)
        # with nothing learned the mistakes are the bills themselves: (100 + 289 + 576 + 1444) / 4
        self.assertAlmostEqual(self.m.loss(0, 0), 602.25)

    def test_slopes_by_hand(self):
        # at w=0, b=0: slope_w = -2 * mean(bill * pizzas) = -2 * 306 / 4, slope_b = -2 * mean(bill) = -2 * 89 / 4
        slope_w, slope_b = self.m.slopes(0.0, 0.0)
        self.assertAlmostEqual(slope_w, -153.0, places=5)
        self.assertAlmostEqual(slope_b, -44.5, places=5)

    def test_finds_the_price_list(self):
        _, w, b, value = self.m.train(1500, 0.05)[-1]
        self.assertAlmostEqual(w, 7.0, places=3)
        self.assertAlmostEqual(b, 3.0, places=3)
        self.assertLess(value, 1e-6)

    def test_without_bias_it_cannot(self):
        # the best single weight is sum(x*y) / sum(x*x) = 306 / 39
        _, w, b, value = self.m.train(300, 0.05, use_bias=False)[-1]
        self.assertAlmostEqual(w, 306 / 39, places=4)
        self.assertEqual(b, 0.0)
        self.assertGreater(value, 2.0)


class Lesson08(Base):
    folder = "08-neuron"

    def test_neuron_by_hand(self):
        self.assertAlmostEqual(self.m.neuron([7, 2.5], 3, (6, 3)), 52.5)
        self.assertAlmostEqual(self.m.neuron([1, 2, 3], 0.5, (1, 1, 1)), 6.5)
        self.assertAlmostEqual(self.m.loss([7, 2.5], 3), 0.0)

    def test_slopes_by_hand(self):
        # at zero: slope of weight i = -2 * mean(bill * input i), slope of the bias = -2 * mean(bill)
        slope_w, slope_b = self.m.slopes([0.0, 0.0], 0.0)
        orders = self.m.ORDERS
        self.assertAlmostEqual(slope_w[0], -2 * sum(t * x[0] for x, t in orders) / len(orders), places=4)
        self.assertAlmostEqual(slope_w[1], -2 * sum(t * x[1] for x, t in orders) / len(orders), places=4)
        self.assertAlmostEqual(slope_b, -2 * sum(t for _, t in orders) / len(orders), places=4)

    def test_finds_the_price_list_and_a_new_order(self):
        _, weights, bias, _ = self.m.train(500, 0.05)[-1]
        self.assertAlmostEqual(weights[0], 7.0, places=2)
        self.assertAlmostEqual(weights[1], 2.5, places=2)
        self.assertAlmostEqual(bias, 3.0, places=2)
        self.assertIn("il modello dice 52.50 euro", run_main(self.m, ["--pizzas", "6", "--drinks", "3"]))


class Lesson09(Base):
    folder = "09-activation"

    def test_sigmoid_by_hand(self):
        self.assertAlmostEqual(self.m.sigmoid(0), 0.5)
        self.assertAlmostEqual(self.m.sigmoid(2) + self.m.sigmoid(-2), 1.0)
        self.assertAlmostEqual(self.m.sigmoid(1000), 1.0)
        self.assertAlmostEqual(self.m.sigmoid(-1000), 0.0)

    def test_neuron_with_and_without_activation(self):
        self.assertAlmostEqual(self.m.neuron([1, 1], -1, (1, 0)), 0.5)
        self.assertAlmostEqual(self.m.neuron([1, 1], -1, (1, 1), None), 1.0)

    def test_learns_both_circuits(self):
        for circuit in ("series", "parallel"):
            data = self.m.CIRCUITS[circuit]
            weights, bias = self.m.train(data, self.m.sigmoid, 2000, 1.0)
            for inputs, truth in data:
                self.assertEqual(round(self.m.neuron(weights, bias, inputs)), truth, (circuit, inputs))

    def test_without_activation_the_answers_leave_the_range(self):
        # the best straight sum for "series" is exactly -0.25, 0.25, 0.25, 0.75
        text = run_main(self.m, ["--activation", "none"])
        self.assertIn("-0.25", text)
        self.assertIn("0.75", text)

    def test_refuses_an_unknown_circuit(self):
        self.refused(["--circuit", "stairs"], "invalid choice")


class Lesson10(Base):
    folder = "10-layers"

    def test_hand_made_network_does_the_staircase_light(self):
        for inputs, truth in self.m.STAIRS:
            answer, hidden = self.m.network(inputs)
            self.assertEqual(round(answer), truth)
            self.assertEqual(round(hidden[0]), 1 if sum(inputs) >= 1 else 0)
            self.assertEqual(round(hidden[1]), 1 if sum(inputs) == 2 else 0)

    def test_one_neuron_alone_stays_at_a_quarter(self):
        weights, bias = self.m.train_single()
        self.assertAlmostEqual(self.m.loss(weights, bias), 0.25, places=3)
        text = run_main(self.m, ["--single"])
        self.assertEqual(text.count("0.50"), 4)

    def test_inside_shows_the_hidden_neurons(self):
        self.assertIn("almeno uno?", run_main(self.m, ["--inside"]))


class Lesson11(Base):
    folder = "11-learning-layers"

    def test_network_by_hand(self):
        # one hidden neuron with weights 0: it says 0.5; final sum = 2 * 0.5 - 1 = 0 -> 0.5
        self.assertAlmostEqual(self.m.network([0, 0, 0, 2, -1], (1, 1), 1), 0.5)
        # no activation: hidden = 1*1 + 1*1 + 0 = 2, final = 3 * 2 + 1 = 7
        self.assertAlmostEqual(self.m.network([1, 1, 0, 3, 1], (1, 1), 1, self.m.straight), 7.0)

    def test_random_start_is_repeatable_and_sized_right(self):
        self.assertEqual(self.m.random_weights(2, 1), self.m.random_weights(2, 1))
        self.assertNotEqual(self.m.random_weights(2, 1), self.m.random_weights(2, 2))
        self.assertEqual(len(self.m.random_weights(2, 1)), 9)
        self.assertEqual(len(self.m.random_weights(3, 1)), 13)

    def test_seed_1_learns_and_seed_2_gets_stuck(self):
        weights, history = self.m.train(3000, 2.0, 1, 2)
        self.assertLess(history[-1][1], 0.01)
        for inputs, truth in self.m.STAIRS:
            self.assertEqual(round(self.m.network(weights, inputs, 2)), truth)
        self.assertGreater(self.m.train(3000, 2.0, 2, 2)[1][-1][1], 0.1)
        self.assertLess(self.m.train(3000, 2.0, 2, 3)[1][-1][1], 0.01)

    def test_without_activation_layers_do_not_help(self):
        _, history = self.m.train(3000, 0.05, 1, 2, self.m.straight)
        self.assertAlmostEqual(history[-1][1], 0.25, places=3)

    def test_refuses_wrong_values(self):
        self.refused(["--hidden", "9"], "da 1 a 8")
        self.refused(["--hidden", "0"], "da 1 a 8")
        self.refused(["--lr", "0"], "deve essere maggiore di 0")


class Lesson12(Base):
    folder = "12-blame"

    def test_formula_matches_nudging(self):
        for weights, bias in (([0.5, -0.3], 0.1), ([0.0, 0.0], 0.0), ([3.0, 2.0], -4.0)):
            nudged_w, nudged_b = self.m.slopes_by_nudging(weights, bias)
            formula_w, formula_b = self.m.slopes_by_formula(weights, bias)
            self.assertAlmostEqual(nudged_w[0], formula_w[0], places=6)
            self.assertAlmostEqual(nudged_w[1], formula_w[1], places=6)
            self.assertAlmostEqual(nudged_b, formula_b, places=6)

    def test_formula_by_hand(self):
        # at zero every answer is 0.5, so each example's blame is 2 * (0.5 - truth) / 4 * 0.25:
        # +0.0625 for the three "off" examples, -0.0625 for the "on" one.
        # only (1, 1) reaches both weights; (0, 1) and (1, 0) reach one each: 0.0625 - 0.0625 = 0
        slope_w, slope_b = self.m.slopes_by_formula([0.0, 0.0], 0.0)
        self.assertAlmostEqual(slope_w[0], 0.0)
        self.assertAlmostEqual(slope_w[1], 0.0)
        self.assertAlmostEqual(slope_b, 0.125)

    def test_one_example_by_hand(self):
        # sum 0.6 -> sigmoid 0.6457 -> 2 * 0.6457 / 4 = 0.3228 -> x 0.6457 x 0.3543 = 0.0739
        text = run_main(self.m, ["--one"])
        for number in ("0.6000", "0.6457", "0.3228", "0.0739 x 0 = 0.0000"):
            self.assertIn(number, text)

    def test_counts_and_same_result(self):
        text = run_main(self.m, ["--check"])
        self.assertIn("24 a tentativi, 4 con la formula", text)
        formula = run_main(self.m, ["--method", "formula"])
        nudge = run_main(self.m, ["--method", "nudge"])
        self.assertIn("w = [5.48, 5.48]   b = -8.31", formula)
        self.assertIn("w = [5.48, 5.48]   b = -8.31", nudge)
        self.assertIn("addestramento: 8000", formula)
        self.assertIn("addestramento: 48000", nudge)


class Lesson13(Base):
    folder = "13-backprop"

    def test_backprop_matches_nudging(self):
        for hidden, seed in ((2, 1), (2, 7), (5, 3), (8, 2)):
            weights = self.m.random_weights(hidden, seed)
            nudged = self.m.slopes_by_nudging(weights, hidden)
            backprop = self.m.slopes_by_backprop(weights, hidden)
            self.assertEqual(len(backprop), 4 * hidden + 1)
            for a, b in zip(nudged, backprop):
                self.assertAlmostEqual(a, b, places=6)

    def test_learns_the_staircase_light(self):
        weights = self.m.train(self.m.slopes_by_backprop, 3000, 2.0, 1, 2)
        self.assertLess(self.m.loss(weights, 2), 0.01)
        for inputs, truth in self.m.STAIRS:
            self.assertEqual(round(self.m.network(weights, inputs, 2)[0]), truth)

    def test_counts(self):
        self.assertIn("72 a tentativi, 4 con la backpropagation", run_main(self.m, ["--check"]))
        self.assertIn("addestramento: 12000", run_main(self.m, ["--method", "backprop"]))
        self.assertIn("addestramento: 7200", run_main(self.m, ["--method", "nudge", "--moves", "100"]))
        self.assertIn("addestramento: 400", run_main(self.m, ["--hidden", "8", "--moves", "100"]))

    def test_refuses_wrong_values(self):
        self.refused(["--hidden", "20"], "da 1 a 8")
        self.refused(["--method", "magic"], "invalid choice")


    def test_blame_through_a_negative_joining_weight_changes_sign(self):
        # same network, joining weight +2 and then -2: the hidden neuron's slopes must swap sign
        # (final sum kept at 0 by the bias, so the answer is 0.5 in both cases on input (1, 1))
        self.m.STAIRS = [((1, 1), 0)]
        plus = self.m.slopes_by_backprop([0, 0, 0, 2, -1], 1)
        minus = self.m.slopes_by_backprop([0, 0, 0, -2, 1], 1)
        # blame = 2 * 0.5 * 0.25 = 0.25; through +-2 and the hidden sigmoid (0.25): +-0.125
        self.assertAlmostEqual(plus[0], 0.125)
        self.assertAlmostEqual(minus[0], -0.125)


class Lesson14(Base):
    folder = "14-workbench"

    def test_only_one_combination_works(self):
        works = []
        for code in range(81):
            choices = [code // 27 % 3 + 1, code // 9 % 3 + 1, code // 3 % 3 + 1, code % 3 + 1]
            if "funziona!" in run_main(self.m, ["--choices", "".join(map(str, choices))]):
                works.append(choices)
        self.assertEqual(works, [[2, 1, 3, 1]])

    def test_the_right_pieces_find_the_price_list(self):
        w, b = self.m.train([2, 1, 3, 1])
        self.assertAlmostEqual(w, 7.0, places=2)
        self.assertAlmostEqual(b, 3.0, places=2)

    def test_the_starting_combination_is_wrong(self):
        self.assertNotIn("funziona!", run_main(self.m, ["--choices", "1111"]))
        self.assertIn("esploso", run_main(self.m, ["--choices", "2132"]))

    def test_refuses_wrong_values(self):
        for bad in ("111", "11111", "1141", "abcd"):
            self.refused(["--choices", bad], "servono quattro cifre fra 1 e 3")


class Pages(unittest.TestCase):
    """The box under a command must show what that command really prints."""

    STEP = re.compile(
        r"```\npython3 (?:en/)?lessons/(?P<folder>[\w-]+)/lesson\.py(?P<args>[^\n]*)\n```\n+"
        r"<details><summary>[^\n]*</summary>\n+(?:<!--[^\n]*-->\n)?```\n(?P<expected>.*?)\n```", re.S)

    def test_expected_boxes_match_real_output(self):
        checked = 0
        for page in [*sorted(LESSONS.glob("*/README.md")), *sorted(ENGLISH.glob("*/README.md"))]:
            for step in self.STEP.finditer(page.read_text()):
                self.assertEqual(step["folder"], page.parent.name)
                real = run_main(load(step["folder"], page.parents[1]), step["args"].split()).rstrip("\n").split("\n")
                shown = step["expected"].split("\n")
                if "  ..." in shown and "  ..." not in real:  # a long output shown as its first and last lines
                    cut = shown.index("  ...")
                    head, tail = shown[:cut], shown[cut + 1:]
                    real = real[:len(head)] + real[len(real) - len(tail):]
                    shown = head + tail
                with self.subTest(page=str(page.parent), args=step["args"].strip()):
                    self.assertEqual([line.rstrip() for line in shown], [line.rstrip() for line in real])
                checked += 1
        self.assertGreaterEqual(checked, 98)

    def test_same_commands_and_same_numbers_in_both_languages(self):
        """The pages can only differ in the words: same steps, same values, same numbers in the boxes."""
        for page in sorted(LESSONS.glob("*/README.md")):
            english = ENGLISH / page.parent.name / "README.md"
            here, there = [list(self.STEP.finditer(p.read_text())) for p in (page, english)]
            with self.subTest(page=page.parent.name):
                self.assertEqual([s["args"] for s in here], [s["args"] for s in there])
                numbers = [re.findall(r"\d+(?:\.\d+)?", "\n".join(s["expected"] for s in steps)) for steps in (here, there)]
                self.assertEqual(sorted(numbers[0]), sorted(numbers[1]))


if __name__ == "__main__":
    unittest.main()
