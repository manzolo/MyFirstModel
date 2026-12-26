"""Lesson 01 - a rule with a hole in it: the weight.

Usage: python3 lesson.py [--weight 0.5]
"""
import argparse

# Four walks: (thousands of steps, kilometres walked).
WALKS = [(2, 1.5), (4, 3.1), (6, 4.4), (8, 6.1)]


def predict(weight, steps):
    """The whole model: multiply the input by the weight."""
    return weight * steps


def bar(km):
    """A strip of blocks as long as the kilometres, to compare by eye."""
    return "█" * max(0, min(60, round(km * 5)))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Try a weight by hand.")
    parser.add_argument("--weight", type=float, default=0.5, help="the weight to try (0.5 if you don't say)")
    args = parser.parse_args(argv)

    print(f"weight = {args.weight}")
    for steps, km in WALKS:
        guess = predict(args.weight, steps)
        print(f"  {steps} thousand steps")
        print(f"    true     {km:5.2f} km  {bar(km)}")
        print(f"    model    {guess:5.2f} km  {bar(guess)}   off by {guess - km:+.2f}")


if __name__ == "__main__":
    main()
