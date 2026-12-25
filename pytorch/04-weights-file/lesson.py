"""PyTorch 4 - the weights file: train once, use it whenever you like.

Usage: python lesson.py --train        writes pytorch/out/digits.pt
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
    parser = argparse.ArgumentParser(description="Il file dei pesi.")
    what = parser.add_mutually_exclusive_group(required=True)
    what.add_argument("--train", action="store_true", help="addestra la rete e salva i pesi")
    what.add_argument("--look", action="store_true", help="guarda dentro il file")
    what.add_argument("--ask", type=int, metavar="N", help="chiedi alla rete salvata la cifra N dell'esame (da 0 a 396)")
    args = parser.parse_args(argv)
    digits_lesson = lesson_3()
    pictures, digits = digits_lesson.load_digits()

    if args.train:
        torch.manual_seed(1)
        network = digits_lesson.build_network(HIDDEN)
        digits_lesson.train(network, pictures[:1400], digits[:1400], 3000)
        save(network)
        print(f"addestrata e salvata: pytorch/out/{WEIGHTS.name}, {WEIGHTS.stat().st_size / 1000:.0f} kB")
        return
    if not WEIGHTS.exists():
        parser.error("il file dei pesi non c'è ancora: prima lancia --train")
    network = load()
    if args.look:
        total = 0
        for name, numbers in network.state_dict().items():
            shape = " x ".join(str(n) for n in numbers.shape)
            print(f"  {name:10s}  {shape:8s}  {numbers.numel():5d} numeri   il primo è {numbers.flatten()[0].item():+.4f}")
            total += numbers.numel()
        print(f"  in tutto {total} numeri: è tutto quello che la rete sa")
        return
    if not 0 <= args.ask < digits_lesson.EXAM:
        parser.error("--ask: da 0 a 396")
    n = len(pictures) - digits_lesson.EXAM + args.ask
    with torch.no_grad():
        scores = network(pictures[n: n + 1])[0].tolist()
    print("\n".join("  |" + row + "|" for row in digits_lesson.picture(pictures[n])))
    best = max(range(10), key=lambda d: scores[d])
    for d, score in enumerate(scores):
        print(f"  {d}   {score:.2f}  {'█' * round(score * 30)}{'   <- la risposta' if d == best else ''}")
    print(f"  era un {digits[n].item()}")


if __name__ == "__main__":
    main()
