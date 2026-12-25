"""Lesson 01 - the loss: one number that says how wrong the model is.

Usage: python3 lesson.py [--w 0.5] [--scan]
"""
import argparse

WALKS = [(2, 1.5), (4, 3.1), (6, 4.4), (8, 6.1)]


def predict(w, x):
    return w * x


# --- new in this lesson -----------------------------------------------------

def loss(w, data=WALKS):
    """Mean squared error: average of (model - truth) squared."""
    total = 0.0
    for x, y in data:
        error = predict(w, x) - y
        total += error * error
    return total / len(data)


def scan(start=0.0, stop=1.5, step=0.1):
    """Loss for many weights in a row: lets you see the valley."""
    rows = []
    count = round((stop - start) / step) + 1
    for i in range(count):
        w = round(start + i * step, 10)
        rows.append((w, loss(w)))
    return rows


def main(argv=None):
    parser = argparse.ArgumentParser(description="Measure how wrong a weight is.")
    parser.add_argument("--w", type=float, default=0.5, help="the weight to try (default 0.5)")
    parser.add_argument("--scan", action="store_true", help="show the loss for w from 0.0 to 1.5")
    args = parser.parse_args(argv)

    if args.scan:
        for w, value in scan():
            print(f"  w = {w:.1f}  loss = {value:7.3f}  {'#' * round(value * 2)}")
    else:
        print(f"w = {args.w}  loss = {loss(args.w):.4f}")


if __name__ == "__main__":
    main()
