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
    parser = argparse.ArgumentParser(description="Senti la pendenza della loss sotto un peso.")
    parser.add_argument("--weight", type=float, default=0.5, help="il peso da provare (0.5 se non lo dici)")
    args = parser.parse_args(argv)

    left, right = args.weight - NUDGE, args.weight + NUDGE
    value = round(slope(args.weight), 3) + 0.0  # "+ 0.0" turns a rounded -0.0 into 0.0
    print(f"peso = {args.weight}   loss = {loss(args.weight):.4f}")
    print(f"  un pelo a sinistra (peso {left:g}): loss = {loss(left):.4f}")
    print(f"  un pelo a destra   (peso {right:g}): loss = {loss(right):.4f}")
    print(f"  pendenza = {value:+.3f}")
    if abs(value) < 0.01:
        print("  è piatto: sei sul fondo della valle")
    elif value < 0:
        print("  se il peso aumenta, la loss scende: il peso deve crescere")
    else:
        print("  se il peso aumenta, la loss sale: il peso deve calare")


if __name__ == "__main__":
    main()
