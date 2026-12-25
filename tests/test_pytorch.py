"""The PyTorch chapter. Run with the project's venv: make test-pytorch"""
import contextlib
import importlib.util
import io
import tempfile
import unittest
from pathlib import Path

import torch

ROOT = Path(__file__).resolve().parent.parent / "pytorch"


def load(folder):
    spec = importlib.util.spec_from_file_location("p" + folder[:2], ROOT / folder / "lesson.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def output(module, argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        module.main(argv)
    return out.getvalue()


class SameNetwork(unittest.TestCase):
    def setUp(self):
        self.m = load("02-same-network")

    def test_same_slopes_as_our_backpropagation(self):
        ours = self.m.our_lesson_13()
        for seed in (1, 2, 7):
            weights = ours.random_weights(2, seed)
            for a, b in zip(ours.slopes_by_backprop(weights, 2), self.m.slopes_by_pytorch(self.m.build_network(weights))):
                self.assertAlmostEqual(a, b, places=12)

    def test_same_training_as_lesson_13(self):
        ours = self.m.our_lesson_13()
        by_hand = ours.train(ours.slopes_by_backprop, 200, 2.0, 1, 2)
        loss = self.m.train(self.m.build_network(ours.random_weights(2, 1)), 200, 2.0)
        self.assertAlmostEqual(loss, ours.loss(by_hand, 2), places=9)


class Digits(unittest.TestCase):
    def setUp(self):
        self.m = load("03-digits")

    def test_data(self):
        pictures, digits = self.m.load_digits()
        self.assertEqual(tuple(pictures.shape), (1797, 64))
        self.assertEqual((pictures.min().item(), pictures.max().item()), (0.0, 1.0))
        self.assertEqual(sorted(set(digits.tolist())), list(range(10)))
        self.assertEqual(1400 + self.m.EXAM, len(pictures))  # study and exam never overlap

    def test_learns_and_memorizes(self):
        self.assertIn("(9", output(self.m, []).splitlines()[-1])          # over 90% on unseen digits
        few = output(self.m, ["--examples", "50"]).splitlines()
        self.assertIn("(100.0%)", few[1])
        self.assertNotIn("(9", few[2])

    def test_right_answers_by_hand(self):
        class Fixed(torch.nn.Module):
            def forward(self, x):
                return torch.eye(10)[[3, 5]]
        self.assertEqual(self.m.right_answers(Fixed(), None, torch.tensor([3, 4])), 1)


class WeightsFile(unittest.TestCase):
    def test_a_saved_network_answers_the_same(self):
        m = load("04-weights-file")
        network = m.lesson_3().build_network(m.HIDDEN)
        dots = torch.rand(5, 64)
        with tempfile.TemporaryDirectory() as tmp:
            m.save(network, Path(tmp) / "w.pt")
            self.assertTrue(torch.equal(network(dots), m.load(Path(tmp) / "w.pt")(dots)))


class Writer(unittest.TestCase):
    def setUp(self):
        self.m = load("05-writer")

    def test_examples_by_hand(self):
        x, y = self.m.examples(torch.arange(20))
        self.assertEqual(len(x), 20 - self.m.CONTEXT)
        self.assertEqual(x[0].tolist(), list(range(16)))
        self.assertEqual(y.tolist(), [16, 17, 18, 19])

    def test_chances_and_writing(self):
        text, letters = self.m.load_text()
        self.assertEqual(len(letters), 69)
        torch.manual_seed(1)
        model = self.m.Writer(len(letters))
        self.assertAlmostEqual(self.m.chances(model, letters, "Pin").sum().item(), 1.0, places=5)
        one, two = [self.m.write(model, letters, "Pin", 20, 1.0, 3) for _ in range(2)]
        self.assertEqual(one, two)
        self.assertEqual(len(one), 23)

    def test_a_few_moves_already_help(self):
        text, letters = self.m.load_text()
        numbers = torch.tensor([letters.index(c) for c in text[:20000]])
        torch.manual_seed(1)
        lines = []
        self.m.train(self.m.Writer(len(letters)), numbers[:18000], numbers[18000:], 120, "cpu", lines.append)
        first, last = [float(line.split("loss =")[1].split()[0]) for line in (lines[0], lines[-1])]
        self.assertGreater(first, 4.0)
        self.assertLess(last, 3.0)


if __name__ == "__main__":
    unittest.main()
