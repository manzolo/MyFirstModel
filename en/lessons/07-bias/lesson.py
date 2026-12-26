"""Lesson 07 - two knobs: a weight and a bias.

Usage: python3 lesson.py [--moves 300] [--lr 0.05] [--no-bias]
"""
import argparse

# Receipts from a pizzeria that delivers: (pizzas, euros paid).
ORDERS = [(1, 10), (2, 17), (3, 24), (5, 38)]
NUDGE = 0.001


# From here on we use the short names everybody uses:
# x = the input, w = the weight, b = the bias.

def predict(w, b, x):
    return w * x + b


def loss(w, b, data=ORDERS):
    total = 0.0
    for x, truth in data:
        mistake = predict(w, b, x) - truth
        total += mistake * mistake
    return total / len(data)


# --- new in this lesson -----------------------------------------------------

def slopes(w, b):
    """One slope for each knob: nudge one, keep the other still."""
    slope_w = (loss(w + NUDGE, b) - loss(w - NUDGE, b)) / (2 * NUDGE)
    slope_b = (loss(w, b + NUDGE) - loss(w, b - NUDGE)) / (2 * NUDGE)
    return slope_w, slope_b


def train(moves, lr, use_bias=True):
    w, b = 0.0, 0.0
    history = [(0, w, b, loss(w, b))]
    for move in range(1, moves + 1):
        slope_w, slope_b = slopes(w, b)
        w = w - lr * slope_w
        if use_bias:
            b = b - lr * slope_b
        history.append((move, w, b, loss(w, b)))
    return history


def positive_float(text):
    value = float(text)
    if value <= 0:
        raise argparse.ArgumentTypeError(f"must be greater than 0: {text}")
    return value


def whole_number(text):
    value = int(text)
    if value < 0:
        raise argparse.ArgumentTypeError(f"cannot be negative: {text}")
    return value


def main(argv=None):
    parser = argparse.ArgumentParser(description="Find the price of a pizza and of the delivery from the receipts.")
    parser.add_argument("--moves", type=whole_number, default=300, help="how many moves to make (300)")
    parser.add_argument("--lr", type=positive_float, default=0.05, help="length of the move (0.05)")
    parser.add_argument("--no-bias", action="store_true", help="keep the bias at zero: only the weight learns")
    args = parser.parse_args(argv)

    history = train(args.moves, args.lr, use_bias=not args.no_bias)
    every = max(1, args.moves // 6)
    for move, w, b, value in history:
        if move % every == 0 or move == args.moves:
            print(f"  move {move:5d}   w = {w:7.3f}   b = {b:7.3f}   loss = {value:9.4f}")

    _, w, b, _ = history[-1]
    print()
    print(" pizzas     paid    the model says")
    for x, truth in ORDERS:
        print(f"  {x:5d}   {truth:6.2f}   {predict(w, b, x):15.2f}")
    print()
    print(f"  for the model: a pizza costs {w:.2f} euros, the delivery {b:.2f} euros")


if __name__ == "__main__":
    main()
