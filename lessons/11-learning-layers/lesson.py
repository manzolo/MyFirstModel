"""Lesson 11 - the network finds its own weights.

Usage: python3 lesson.py [--moves 3000] [--lr 2.0] [--seed 1] [--hidden 2] [--activation sigmoid|none]
"""
import argparse
import math
import random

STAIRS = [((0, 0), 0), ((0, 1), 1), ((1, 0), 1), ((1, 1), 0)]
NUDGE = 0.001


def sigmoid(total):
    total = max(-60.0, min(60.0, total))
    return 1 / (1 + math.exp(-total))


def straight(total):
    """No activation at all: the sum goes out as it is."""
    return total


# --- new in this lesson -----------------------------------------------------

# All the weights of the network live in one flat list:
#   3 numbers for each hidden neuron (two weights and a bias),
#   then one weight per hidden neuron for the final neuron, and its bias.

def network(weights, inputs, hidden_count, activation=sigmoid):
    hidden = []
    for h in range(hidden_count):
        w1, w2, b = weights[3 * h: 3 * h + 3]
        hidden.append(activation(w1 * inputs[0] + w2 * inputs[1] + b))
    total = weights[-1]
    for h in range(hidden_count):
        total += weights[3 * hidden_count + h] * hidden[h]
    return activation(total)


def loss(weights, hidden_count, activation=sigmoid):
    total = 0.0
    for inputs, truth in STAIRS:
        mistake = network(weights, inputs, hidden_count, activation) - truth
        total += mistake * mistake
    return total / len(STAIRS)


def slopes(weights, hidden_count, activation=sigmoid):
    """The same trick as always, once for every weight in the list."""
    result = []
    for i in range(len(weights)):
        up, down = list(weights), list(weights)
        up[i] += NUDGE
        down[i] -= NUDGE
        result.append((loss(up, hidden_count, activation) - loss(down, hidden_count, activation)) / (2 * NUDGE))
    return result


def random_weights(hidden_count, seed):
    """Start from small random numbers: from all zeros the hidden neurons would stay twins forever."""
    dice = random.Random(seed)
    return [dice.uniform(-1, 1) for _ in range(4 * hidden_count + 1)]


def train(moves, lr, seed, hidden_count, activation=sigmoid):
    weights = random_weights(hidden_count, seed)
    history = [(0, loss(weights, hidden_count, activation))]
    for move in range(1, moves + 1):
        slope = slopes(weights, hidden_count, activation)
        weights = [w - lr * s for w, s in zip(weights, slope)]
        history.append((move, loss(weights, hidden_count, activation)))
    return weights, history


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


def hidden_number(text):
    value = int(text)
    if not 1 <= value <= 8:
        raise argparse.ArgumentTypeError(f"da 1 a 8: {text}")
    return value


def main(argv=None):
    parser = argparse.ArgumentParser(description="La rete trova da sola i pesi per la luce delle scale.")
    parser.add_argument("--moves", type=whole_number, default=3000, help="quante mosse fare (3000)")
    parser.add_argument("--lr", type=positive_float, default=2.0, help="lunghezza della mossa (2.0)")
    parser.add_argument("--seed", type=int, default=1, help="il seme dei numeri casuali di partenza (1)")
    parser.add_argument("--hidden", type=hidden_number, default=2, help="quanti neuroni nel primo strato (2)")
    parser.add_argument("--activation", choices=["sigmoid", "none"], default="sigmoid", help="con o senza attivazione")
    args = parser.parse_args(argv)

    activation = sigmoid if args.activation == "sigmoid" else straight
    lr = args.lr if activation is sigmoid else min(args.lr, 0.05)  # without the squash, long moves blow up
    weights, history = train(args.moves, lr, args.seed, args.hidden, activation)

    print(f"rete con {args.hidden} neuroni nel primo strato: {len(weights)} pesi, partiti a caso (seme {args.seed})")
    every = max(1, args.moves // 6)
    for move, value in history:
        if move % every == 0 or move == args.moves:
            print(f"  mossa {move:5d}   loss = {value:.4f}  {'█' * min(40, round(value * 120))}")
    print("  interruttori   lampadina   la rete dice")
    for inputs, truth in STAIRS:
        print(f"  {inputs[0]}  {inputs[1]}           {truth}           {network(weights, inputs, args.hidden, activation):6.2f}")
    final = history[-1][1]
    print("  ha imparato" if final < 0.01 else "  non ha imparato: prova un altro --seed, più --moves o un neurone in più (--hidden 3)")


if __name__ == "__main__":
    main()
