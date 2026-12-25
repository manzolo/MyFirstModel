"""Lesson 00 - one number in, one weight, one number out.

Usage: python3 lesson.py [--w 0.5]
"""
import argparse

# Four walks: (thousands of steps, kilometres walked).
WALKS = [(2, 1.5), (4, 3.1), (6, 4.4), (8, 6.1)]


def predict(w, x):
    """The whole model: multiply the input by the weight."""
    return w * x


def main(argv=None):
    parser = argparse.ArgumentParser(description="Try a weight by hand.")
    parser.add_argument("--w", type=float, default=0.5, help="the weight to try (default 0.5)")
    args = parser.parse_args(argv)

    print(f"weight w = {args.w}")
    for x, y in WALKS:
        guess = predict(args.w, x)
        print(f"  {x} thousand steps -> model {guess:.2f} km, truth {y:.2f} km, off by {guess - y:+.2f}")


if __name__ == "__main__":
    main()
