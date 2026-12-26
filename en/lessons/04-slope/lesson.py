"""Lesson 04 - the slope: which way should the weight move?

Usage: python3 lesson.py [--weight 0.5]
"""
import argparse

WALKS = [(2, 1.5), (4, 3.1), (6, 4.4), (8, 6.1)]


def predict(weight, steps):
    return weight * steps


def loss(weight, data=WALKS):
    total = 0.0
    for steps, km in data:
        mistake = predict(weight, steps) - km
        total += mistake * mistake
    return total / len(data)


# --- new in this lesson -----------------------------------------------------

NUDGE = 0.001  # "a hair": how far we move the weight to feel the ground


def slope(weight):
    """Move the weight a hair both ways and see how the loss changes."""
    return (loss(weight + NUDGE) - loss(weight - NUDGE)) / (2 * NUDGE)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Feel the slope of the loss under a weight.")
    parser.add_argument("--weight", type=float, default=0.5, help="the weight to try (0.5 if you don't say)")
    args = parser.parse_args(argv)

    left, right = args.weight - NUDGE, args.weight + NUDGE
    value = round(slope(args.weight), 3) + 0.0  # "+ 0.0" turns a rounded -0.0 into 0.0
    print(f"weight = {args.weight}   loss = {loss(args.weight):.4f}")
    print(f"  a hair to the left  (weight {left:g}): loss = {loss(left):.4f}")
    print(f"  a hair to the right (weight {right:g}): loss = {loss(right):.4f}")
    print(f"  slope = {value:+.3f}")
    if abs(value) < 0.01:
        print("  it is flat: you are at the bottom of the valley")
    elif value < 0:
        print("  if the weight grows, the loss drops: the weight must grow")
    else:
        print("  if the weight grows, the loss rises: the weight must shrink")


if __name__ == "__main__":
    main()
