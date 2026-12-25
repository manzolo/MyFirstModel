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
        raise argparse.ArgumentTypeError(f"deve essere maggiore di 0: {text}")
    return value


def whole_number(text):
    value = int(text)
    if value < 0:
        raise argparse.ArgumentTypeError(f"non può essere negativo: {text}")
    return value


def main(argv=None):
    parser = argparse.ArgumentParser(description="Un neurone scopre il listino dagli scontrini.")
    parser.add_argument("--moves", type=whole_number, default=500, help="quante mosse fare (500)")
    parser.add_argument("--lr", type=positive_float, default=0.05, help="lunghezza della mossa (0.05)")
    parser.add_argument("--pizzas", type=whole_number, help="un ordine nuovo: quante pizze")
    parser.add_argument("--drinks", type=whole_number, default=0, help="un ordine nuovo: quante bibite")
    args = parser.parse_args(argv)

    history = train(args.moves, args.lr)
    every = max(1, args.moves // 5)
    for move, weights, bias, value in history:
        if move % every == 0 or move == args.moves:
            print(f"  mossa {move:5d}   w = [{weights[0]:6.3f}, {weights[1]:6.3f}]   b = {bias:6.3f}   loss = {value:9.4f}")

    _, weights, bias, _ = history[-1]
    print()
    print(f"  per il modello: pizza {weights[0]:.2f} euro, bibita {weights[1]:.2f} euro, consegna {bias:.2f} euro")
    if args.pizzas is not None:
        bill = neuron(weights, bias, (args.pizzas, args.drinks))
        print(f"  ordine mai visto, {args.pizzas} pizze e {args.drinks} bibite: il modello dice {bill:.2f} euro")


if __name__ == "__main__":
    main()
