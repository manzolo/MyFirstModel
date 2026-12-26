"""Lesson 14 - the workbench: put the training back together yourself.

Usage: python3 lesson.py --show
       python3 lesson.py --choices 1111
"""
import argparse
import math

# Receipts from lesson 07: (pizzas, euros paid). The truth: 7 euros each, 3 for the delivery.
ORDERS = [(1, 10), (2, 17), (3, 24), (5, 38)]
LR = 0.05
MOVES = 300

# Four holes, three pieces to choose from for each. (what it says, what it does)
MODEL = [
    ("w + x + b", lambda w, b, x: w + x + b),
    ("w * x + b", lambda w, b, x: w * x + b),
    ("w * x", lambda w, b, x: w * x),
]
LOSS = [
    ("average of the squared mistakes", lambda mistakes: sum(m * m for m in mistakes) / len(mistakes)),
    ("sum of the mistakes, signs included", lambda mistakes: sum(mistakes)),
    ("the mistake on the first example only", lambda mistakes: mistakes[0] * mistakes[0]),
]
SLOPE = [
    ("loss a hair to the right", lambda right, left, nudge: right),
    ("(loss on the right + loss on the left) / 2 hairs", lambda right, left, nudge: (right + left) / (2 * nudge)),
    ("(loss on the right - loss on the left) / 2 hairs", lambda right, left, nudge: (right - left) / (2 * nudge)),
]
MOVE = [
    ("weight - learning rate x slope", lambda weight, slope: weight - LR * slope),
    ("weight + learning rate x slope", lambda weight, slope: weight + LR * slope),
    ("weight - learning rate", lambda weight, slope: weight - LR),
]
HOLES = [("the model", MODEL), ("the loss", LOSS), ("the slope", SLOPE), ("the move", MOVE)]


def train(choices):
    """Run the training made of the four chosen pieces. Returns w, b."""
    model, loss_of, slope_of, move = [pieces[c - 1][1] for c, (_, pieces) in zip(choices, HOLES)]

    def loss(w, b):
        return loss_of([model(w, b, x) - truth for x, truth in ORDERS])

    w, b, nudge = 0.0, 0.0, 0.001
    for _ in range(MOVES):
        slope_w = slope_of(loss(w + nudge, b), loss(w - nudge, b), nudge)
        slope_b = slope_of(loss(w, b + nudge), loss(w, b - nudge), nudge)
        w, b = move(w, slope_w), move(b, slope_b)
        if not (math.isfinite(w) and math.isfinite(b)) or max(abs(w), abs(b)) > 1e9:
            return math.inf, math.inf
    return w, b


def four_digits(text):
    if len(text) != 4 or any(c not in "123" for c in text):
        raise argparse.ArgumentTypeError(f"it takes four digits from 1 to 3, for example 1111: {text}")
    return [int(c) for c in text]


def main(argv=None):
    parser = argparse.ArgumentParser(description="Put the training back together: four holes, three pieces for each.")
    parser.add_argument("--show", action="store_true", help="show the pieces to choose from")
    parser.add_argument("--choices", type=four_digits, default=[1, 1, 1, 1], help="one piece per hole, for example 1111")
    args = parser.parse_args(argv)

    if args.show:
        for number, (name, pieces) in enumerate(HOLES, 1):
            print(f"hole {number}: {name}")
            for n, (says, _) in enumerate(pieces, 1):
                print(f"   {n})  {says}")
        return

    for number, (choice, (name, pieces)) in enumerate(zip(args.choices, HOLES), 1):
        print(f"  hole {number}, {name}: {pieces[choice - 1][0]}")
    w, b = train(args.choices)
    model = MODEL[args.choices[0] - 1][1]
    if math.isinf(w):
        print("the training blew up: the weights became enormous")
        return
    print(" pizzas     paid    the model says")
    worst = 0.0
    for x, truth in ORDERS:
        answer = model(w, b, x)
        worst = max(worst, abs(answer - truth))
        print(f"  {x:5d}   {truth:6.2f}   {answer:15.2f}")
    if worst < 0.05:
        print(f"it works! a pizza {w:.2f} euros, the delivery {b:.2f} euros")
    else:
        print(f"it has not learned: off by up to {worst:.2f} euros")


if __name__ == "__main__":
    main()
