"""Lesson 06 - the learning rate: how long is each move?

Usage: python3 lesson.py [--lr 0.01] [--moves 20] [--start 0.0]
"""
import argparse

WALKS = [(2, 1.5), (4, 3.1), (6, 4.4), (8, 6.1)]
NUDGE = 0.001


def predict(weight, steps):
    return weight * steps


def loss(weight, data=WALKS):
    total = 0.0
    for steps, km in data:
        mistake = predict(weight, steps) - km
        total += mistake * mistake
    return total / len(data)


def slope(weight):
    return (loss(weight + NUDGE) - loss(weight - NUDGE)) / (2 * NUDGE)


# --- changed in this lesson: the length of the move is now yours to choose ---

def train(weight, moves, lr):
    """lr is the learning rate: how long each move is."""
    history = [(0, weight, loss(weight))]
    for move in range(1, moves + 1):
        weight = weight - lr * slope(weight)
        history.append((move, weight, loss(weight)))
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
    parser = argparse.ArgumentParser(description="Choose the length of the move.")
    parser.add_argument("--lr", type=positive_float, default=0.01, help="learning rate: length of the move (0.01)")
    parser.add_argument("--moves", type=whole_number, default=20, help="how many moves to make (20)")
    parser.add_argument("--start", type=float, default=0.0, help="the starting weight (0)")
    args = parser.parse_args(argv)

    history = train(args.start, args.moves, args.lr)
    shown = history if len(history) <= 25 else history[:8] + [None] + history[-3:]
    for row in shown:
        if row is None:
            print("  ...")
            continue
        move, weight, value = row
        strip = "█" * min(14, round(value))
        print(f"  move {move:4d}  weight = {weight:12.4f}   loss = {value:14.4f}  {strip}")

    first, last = history[0][2], history[-1][2]
    if last > first:
        print("  the loss went up: the moves are too long")
    elif last > 0.01:
        print("  the loss is going down but is not at the bottom yet (0.0068)")
    else:
        print("  reached the bottom")


if __name__ == "__main__":
    main()
