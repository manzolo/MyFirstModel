"""Lesson 00 - a normal program: a person writes the rule.

Usage: python3 lesson.py [--steps 4000] [--examples]
"""
import argparse

STRIDE = 0.75  # metres per step: somebody measured it and typed it here

# Four walks somebody really did: (steps, kilometres).
WALKS = [(2000, 1.5), (4000, 3.1), (6000, 4.4), (8000, 6.1)]


def kilometres(steps):
    """The rule, written by hand."""
    return steps * STRIDE / 1000


def whole_number(text):
    value = int(text)
    if value < 0:
        raise argparse.ArgumentTypeError(f"cannot be negative: {text}")
    return value


def main(argv=None):
    parser = argparse.ArgumentParser(description="A normal program: a person writes the rule.")
    parser.add_argument("--steps", type=whole_number, default=4000, help="how many steps (4000 if you don't say)")
    parser.add_argument("--examples", action="store_true", help="show four measured walks")
    args = parser.parse_args(argv)

    if args.examples:
        print("Four measured walks (nobody told us how long a step is):")
        for steps, km in WALKS:
            print(f"  {steps} steps  ->  {km} km")
    else:
        print(f"{args.steps} steps are {kilometres(args.steps):.2f} km")
        print(f"(rule written by hand: one step = {STRIDE} metres)")


if __name__ == "__main__":
    main()
