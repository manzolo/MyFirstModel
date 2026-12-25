"""Lesson 02 - the slope (gradient): which way should the weight move?

Usage: python3 lesson.py [--w 0.5]
"""
import argparse

WALKS = [(2, 1.5), (4, 3.1), (6, 4.4), (8, 6.1)]


def predict(w, x):
    return w * x


def loss(w, data=WALKS):
    total = 0.0
    for x, y in data:
        error = predict(w, x) - y
        total += error * error
    return total / len(data)


# --- new in this lesson -----------------------------------------------------

def slope(w, eps=0.001):
    """Nudge the weight a little both ways and see how the loss changes."""
    return (loss(w + eps) - loss(w - eps)) / (2 * eps)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Feel the slope of the loss under a weight.")
    parser.add_argument("--w", type=float, default=0.5, help="the weight to try (default 0.5)")
    args = parser.parse_args(argv)

    s = round(slope(args.w), 3) + 0.0  # "+ 0.0" turns a rounded -0.0 into 0.0
    print(f"w = {args.w}  loss = {loss(args.w):.4f}  slope = {s:+.3f}")
    if abs(s) < 0.01:
        print("  flat: this is the bottom of the valley")
    elif s < 0:
        print("  downhill is to the right: make w bigger")
    else:
        print("  downhill is to the left: make w smaller")


if __name__ == "__main__":
    main()
