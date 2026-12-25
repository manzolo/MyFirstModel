"""Lesson 03 - training: the weight corrects itself.

Usage: python3 lesson.py [--w 0.0] [--lr 0.01] [--steps 20]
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


def slope(w, eps=0.001):
    return (loss(w + eps) - loss(w - eps)) / (2 * eps)


# --- new in this lesson -----------------------------------------------------

def train(w, lr, steps):
    """Repeat: feel the slope, take a small step downhill."""
    history = [(0, w, loss(w))]
    for step in range(1, steps + 1):
        w = w - lr * slope(w)
        history.append((step, w, loss(w)))
    return history


def positive_float(text):
    value = float(text)
    if value <= 0:
        raise argparse.ArgumentTypeError(f"must be greater than 0, got {text}")
    return value


def whole_number(text):
    value = int(text)
    if value < 0:
        raise argparse.ArgumentTypeError(f"cannot be negative, got {text}")
    return value


def main(argv=None):
    parser = argparse.ArgumentParser(description="Let the weight learn by itself.")
    parser.add_argument("--w", type=float, default=0.0, help="starting weight (default 0.0)")
    parser.add_argument("--lr", type=positive_float, default=0.01, help="learning rate: size of each step (default 0.01)")
    parser.add_argument("--steps", type=whole_number, default=20, help="how many steps (default 20)")
    args = parser.parse_args(argv)

    for step, w, value in train(args.w, args.lr, args.steps):
        print(f"  step {step:3d}  w = {w:10.4f}  loss = {value:12.4f}")


if __name__ == "__main__":
    main()
