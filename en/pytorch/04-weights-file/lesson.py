"""PyTorch 4 - the weights file: train once, use it whenever you like.

Usage: python lesson.py --train        writes en/pytorch/out/digits.pt
       python lesson.py --look         what is inside the file
       python lesson.py --ask 7        ask the saved network about digit number 7 of the exam
"""
import argparse
import importlib.util
from pathlib import Path

import torch

HERE = Path(__file__).resolve().parent
WEIGHTS = HERE.parent / "out" / "digits.pt"
HIDDEN = 32


def lesson_3():
    spec = importlib.util.spec_from_file_location("digits", HERE.parent / "03-digits" / "lesson.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def save(network, path=WEIGHTS):
    path.parent.mkdir(exist_ok=True)
    torch.save(network.state_dict(), path)


def load(path=WEIGHTS):
    """An empty network of the right shape, then the saved numbers poured into it. No training."""
    network = lesson_3().build_network(HIDDEN)
    network.load_state_dict(torch.load(path, weights_only=True))
    return network


def main(argv=None):
    parser = argparse.ArgumentParser(description="The weights file.")
    what = parser.add_mutually_exclusive_group(required=True)
    what.add_argument("--train", action="store_true", help="train the network and save the weights")
    what.add_argument("--look", action="store_true", help="look inside the file")
    what.add_argument("--ask", type=int, metavar="N", help="ask the saved network about digit N of the exam (0 to 396)")
    args = parser.parse_args(argv)
    digits_lesson = lesson_3()
    pictures, digits = digits_lesson.load_digits()

    if args.train:
        torch.manual_seed(1)
        network = digits_lesson.build_network(HIDDEN)
        digits_lesson.train(network, pictures[:1400], digits[:1400], 3000)
        save(network)
        print(f"trained and saved: en/pytorch/out/{WEIGHTS.name}, {WEIGHTS.stat().st_size / 1000:.0f} kB")
        return
    if not WEIGHTS.exists():
        parser.error("there is no weights file yet: run --train first")
    network = load()
    if args.look:
        total = 0
        for name, numbers in network.state_dict().items():
            shape = " x ".join(str(n) for n in numbers.shape)
            print(f"  {name:10s}  {shape:8s}  {numbers.numel():5d} numbers   the first is {numbers.flatten()[0].item():+.4f}")
            total += numbers.numel()
        print(f"  {total} numbers in all: that is everything the network knows")
        return
    if not 0 <= args.ask < digits_lesson.EXAM:
        parser.error("--ask: from 0 to 396")
    n = len(pictures) - digits_lesson.EXAM + args.ask
    with torch.no_grad():
        scores = network(pictures[n: n + 1])[0].tolist()
    print("\n".join("  |" + row + "|" for row in digits_lesson.picture(pictures[n])))
    best = max(range(10), key=lambda d: scores[d])
    for d, score in enumerate(scores):
        print(f"  {d}   {score:.2f}  {'█' * round(score * 30)}{'   <- the answer' if d == best else ''}")
    print(f"  it was a {digits[n].item()}")


if __name__ == "__main__":
    main()
