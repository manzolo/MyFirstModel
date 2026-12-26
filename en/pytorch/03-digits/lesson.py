"""PyTorch 3 - handwritten digits, and the exam on digits never seen before.

Usage: python lesson.py --show 3
       python lesson.py [--examples 1400] [--hidden 32] [--moves 3000]
"""
import argparse
from pathlib import Path

import torch

DATA = Path(__file__).resolve().parents[3] / "pytorch" / "data" / "digits.csv"
EXAM = 397  # digits kept aside: the network never trains on them


def load_digits():
    """Return pictures (64 dots from 0 to 1) and the digit each one shows, always in the same shuffled order."""
    rows = [[int(v) for v in line.split(",")] for line in DATA.read_text().splitlines()]
    table = torch.tensor(rows, dtype=torch.float32)
    order = torch.randperm(len(table), generator=torch.Generator().manual_seed(0))
    table = table[order]
    return table[:, :64] / 16, table[:, 64].long()


def picture(dots):
    shades = " .:-=+*#%@"
    return ["".join(shades[min(9, int(v * 9.99))] * 2 for v in dots[r * 8: r * 8 + 8].tolist()) for r in range(8)]


def build_network(hidden):
    return torch.nn.Sequential(
        torch.nn.Linear(64, hidden), torch.nn.Sigmoid(),
        torch.nn.Linear(hidden, 10), torch.nn.Sigmoid(),
    )


def train(network, pictures, digits, moves, lr=5.0):
    # the right answer for a 3 is: 0 0 0 1 0 0 0 0 0 0
    truth = torch.nn.functional.one_hot(digits, 10).float()
    optimizer = torch.optim.SGD(network.parameters(), lr=lr)
    for _ in range(moves):
        optimizer.zero_grad()
        loss = ((network(pictures) - truth) ** 2).mean()
        loss.backward()
        optimizer.step()


def right_answers(network, pictures, digits):
    """How many pictures get the right digit: the final neuron with the highest score wins."""
    with torch.no_grad():
        return (network(pictures).argmax(dim=1) == digits).sum().item()


def main(argv=None):
    parser = argparse.ArgumentParser(description="Recognise handwritten digits.")
    parser.add_argument("--show", type=int, metavar="N", help="just show N digits")
    parser.add_argument("--examples", type=int, default=1400, help="digits to study (from 10 to 1400)")
    parser.add_argument("--hidden", type=int, default=32, help="neurons in the first layer (32)")
    parser.add_argument("--moves", type=int, default=3000, help="how many moves to make (3000)")
    args = parser.parse_args(argv)
    if not 10 <= args.examples <= 1400 or not 1 <= args.hidden <= 1000 or args.moves < 0:
        parser.error("--examples from 10 to 1400, --hidden from 1 to 1000, --moves from 0 up")

    pictures, digits = load_digits()
    if args.show is not None:
        for i in range(max(0, min(args.show, 10))):
            print(f"this is a {digits[i].item()}")
            print("\n".join("  |" + row + "|" for row in picture(pictures[i])))
        return

    torch.manual_seed(1)
    network = build_network(args.hidden)
    study, study_digits = pictures[:args.examples], digits[:args.examples]
    exam, exam_digits = pictures[-EXAM:], digits[-EXAM:]
    train(network, study, study_digits, args.moves)
    print(f"network 64 -> {args.hidden} -> 10, {sum(p.numel() for p in network.parameters())} weights, {args.moves} moves")
    a, b = right_answers(network, study, study_digits), right_answers(network, exam, exam_digits)
    print(f"  digits studied:    {a:4d} right out of {len(study):4d}   ({100 * a / len(study):.1f}%)")
    print(f"  digits never seen: {b:4d} right out of {len(exam):4d}   ({100 * b / len(exam):.1f}%)")


if __name__ == "__main__":
    main()
