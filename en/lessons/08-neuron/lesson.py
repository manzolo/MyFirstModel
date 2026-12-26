"""Lesson 08 - the neuron: many inputs, one weight each, one bias.

Usage: python3 lesson.py [--moves 500] [--lr 0.05] [--pizzas 6 --drinks 3]
"""
import argparse

# Receipts: ((pizzas, drinks), euros paid).
ORDERS = [((1, 0), 10.0), ((2, 1), 19.5), ((1, 2), 15.0), ((3, 2), 29.0),
          ((2, 4), 27.0), ((4, 1), 33.5), ((0, 3), 10.5)]
NUDGE = 0.001


# --- new in this lesson -----------------------------------------------------

def neuron(weights, bias, inputs):
    """Each input times its own weight, all added up, plus the bias."""
    total = bias
    for w, x in zip(weights, inputs):
        total += w * x
    return total


def loss(weights, bias, data=ORDERS):
    total = 0.0
    for inputs, truth in data:
        mistake = neuron(weights, bias, inputs) - truth
        total += mistake * mistake
    return total / len(data)


def slopes(weights, bias):
    """One slope per weight (nudge them one at a time), and one for the bias."""
    slope_w = []
    for i in range(len(weights)):
        up, down = list(weights), list(weights)
        up[i] += NUDGE
        down[i] -= NUDGE
        slope_w.append((loss(up, bias) - loss(down, bias)) / (2 * NUDGE))
    slope_b = (loss(weights, bias + NUDGE) - loss(weights, bias - NUDGE)) / (2 * NUDGE)
    return slope_w, slope_b


def train(moves, lr):
    weights, bias = [0.0, 0.0], 0.0
    history = [(0, list(weights), bias, loss(weights, bias))]
    for move in range(1, moves + 1):
        slope_w, slope_b = slopes(weights, bias)
        for i in range(len(weights)):
            weights[i] = weights[i] - lr * slope_w[i]
        bias = bias - lr * slope_b
        history.append((move, list(weights), bias, loss(weights, bias)))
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
    parser = argparse.ArgumentParser(description="A neuron works out the price list from the receipts.")
    parser.add_argument("--moves", type=whole_number, default=500, help="how many moves to make (500)")
    parser.add_argument("--lr", type=positive_float, default=0.05, help="length of the move (0.05)")
    parser.add_argument("--pizzas", type=whole_number, help="a new order: how many pizzas")
    parser.add_argument("--drinks", type=whole_number, default=0, help="a new order: how many drinks")
    args = parser.parse_args(argv)

    history = train(args.moves, args.lr)
    every = max(1, args.moves // 5)
    for move, weights, bias, value in history:
        if move % every == 0 or move == args.moves:
            print(f"  move {move:5d}   w = [{weights[0]:6.3f}, {weights[1]:6.3f}]   b = {bias:6.3f}   loss = {value:9.4f}")

    _, weights, bias, _ = history[-1]
    print()
    print(f"  for the model: pizza {weights[0]:.2f} euros, drink {weights[1]:.2f} euros, delivery {bias:.2f} euros")
    if args.pizzas is not None:
        bill = neuron(weights, bias, (args.pizzas, args.drinks))
        print(f"  an order never seen, {args.pizzas} pizzas and {args.drinks} drinks: the model says {bill:.2f}")


if __name__ == "__main__":
    main()
