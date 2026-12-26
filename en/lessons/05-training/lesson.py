"""Lesson 05 - training: the weight corrects itself.

Usage: python3 lesson.py [--start 0.0] [--moves 20]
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


# --- new in this lesson -----------------------------------------------------

STEP_SIZE = 0.01  # how long each move is (next lesson is all about this number)


def train(weight, moves, step_size=STEP_SIZE):
    """Repeat: feel the slope, move a little downhill."""
    history = [(0, weight, loss(weight))]
    for move in range(1, moves + 1):
        weight = weight - step_size * slope(weight)
        history.append((move, weight, loss(weight)))
    return history


def whole_number(text):
    value = int(text)
    if value < 0:
        raise argparse.ArgumentTypeError(f"cannot be negative: {text}")
    return value


def main(argv=None):
    parser = argparse.ArgumentParser(description="Let the weight learn by itself.")
    parser.add_argument("--start", type=float, default=0.0, help="the starting weight (0 if you don't say)")
    parser.add_argument("--moves", type=whole_number, default=20, help="how many moves to make (20)")
    args = parser.parse_args(argv)

    for move, weight, value in train(args.start, args.moves):
        strip = "█" * min(25, round(value))
        print(f"  move {move:3d}   weight = {weight:7.4f}   loss = {value:8.4f}  {strip}")


if __name__ == "__main__":
    main()
