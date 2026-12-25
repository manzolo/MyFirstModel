"""Lesson 13 - backpropagation: the blame crosses the layers.

Usage: python3 lesson.py [--check] [--method backprop|nudge] [--moves 3000] [--lr 2.0] [--seed 1] [--hidden 2]
"""
import argparse
import math
import random

STAIRS = [((0, 0), 0), ((0, 1), 1), ((1, 0), 1), ((1, 1), 0)]
NUDGE = 0.001
calls = 0  # how many times the whole network has been computed


def sigmoid(total):
    total = max(-60.0, min(60.0, total))
    return 1 / (1 + math.exp(-total))


def network(weights, inputs, hidden_count):
    """The network of lesson 11. It also hands back what the hidden neurons said."""
    global calls
    calls += 1
    hidden = []
    for h in range(hidden_count):
        w1, w2, b = weights[3 * h: 3 * h + 3]
        hidden.append(sigmoid(w1 * inputs[0] + w2 * inputs[1] + b))
    total = weights[-1]
    for h in range(hidden_count):
        total += weights[3 * hidden_count + h] * hidden[h]
    return sigmoid(total), hidden


def loss(weights, hidden_count):
    total = 0.0
    for inputs, truth in STAIRS:
        answer, _ = network(weights, inputs, hidden_count)
        total += (answer - truth) * (answer - truth)
    return total / len(STAIRS)


def slopes_by_nudging(weights, hidden_count):
    result = []
    for i in range(len(weights)):
        up, down = list(weights), list(weights)
        up[i] += NUDGE
        down[i] -= NUDGE
        result.append((loss(up, hidden_count) - loss(down, hidden_count)) / (2 * NUDGE))
    return result


# --- new in this lesson -----------------------------------------------------

def slopes_by_backprop(weights, hidden_count):
    """One pass forward to get the answers, one pass backward to share out the blame."""
    result = [0.0] * len(weights)
    final = 3 * hidden_count  # where the final neuron's weights start in the list
    for inputs, truth in STAIRS:
        answer, hidden = network(weights, inputs, hidden_count)

        # the final neuron: exactly as in lesson 12
        blame = 2 * (answer - truth) / len(STAIRS) * answer * (1 - answer)
        result[-1] += blame
        for h in range(hidden_count):
            result[final + h] += blame * hidden[h]

            # one layer back: hidden neuron h gets the blame through the weight that joins it
            # to the final neuron, then through its own sigmoid
            blame_h = blame * weights[final + h] * hidden[h] * (1 - hidden[h])
            result[3 * h] += blame_h * inputs[0]
            result[3 * h + 1] += blame_h * inputs[1]
            result[3 * h + 2] += blame_h
    return result


def random_weights(hidden_count, seed):
    dice = random.Random(seed)
    return [dice.uniform(-1, 1) for _ in range(4 * hidden_count + 1)]


def train(method, moves, lr, seed, hidden_count):
    weights = random_weights(hidden_count, seed)
    for _ in range(moves):
        slope = method(weights, hidden_count)
        weights = [w - lr * s for w, s in zip(weights, slope)]
    return weights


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
    global calls
    parser = argparse.ArgumentParser(description="La backpropagation: tutte le pendenze in un colpo solo.")
    parser.add_argument("--check", action="store_true", help="confronta le pendenze dei due metodi, senza addestrare")
    parser.add_argument("--method", choices=["backprop", "nudge"], default="backprop", help="backprop, o a tentativi (nudge)")
    parser.add_argument("--moves", type=whole_number, default=3000, help="quante mosse fare (3000)")
    parser.add_argument("--lr", type=positive_float, default=2.0, help="lunghezza della mossa (2.0)")
    parser.add_argument("--seed", type=int, default=1, help="il seme dei numeri casuali di partenza (1)")
    parser.add_argument("--hidden", type=hidden_number, default=2, help="quanti neuroni nel primo strato (2)")
    args = parser.parse_args(argv)

    if args.check:
        weights = random_weights(args.hidden, args.seed)
        calls = 0
        nudged = slopes_by_nudging(weights, args.hidden)
        nudge_calls = calls
        calls = 0
        backprop = slopes_by_backprop(weights, args.hidden)
        backprop_calls = calls
        print(f"le {len(weights)} pendenze della rete, pesi di partenza del seme {args.seed}")
        print("   peso   a tentativi   backpropagation")
        for i in range(len(weights)):
            print(f"  {i + 1:5d}   {nudged[i]:+11.6f}   {backprop[i]:+15.6f}")
        worst = max(abs(a - b) for a, b in zip(nudged, backprop))
        print(f"  differenza più grande: {worst:.9f}")
        print(f"  calcoli della rete: {nudge_calls} a tentativi, {backprop_calls} con la backpropagation")
        return

    calls = 0
    method = slopes_by_backprop if args.method == "backprop" else slopes_by_nudging
    weights = train(method, args.moves, args.lr, args.seed, args.hidden)
    used = calls
    name = "backpropagation" if args.method == "backprop" else "a tentativi"
    print(f"{args.hidden} neuroni nel primo strato, {len(weights)} pesi, {args.moves} mosse")
    print(f"pendenze: {name}")
    print("  interruttori   lampadina   la rete dice")
    for inputs, truth in STAIRS:
        answer, _ = network(weights, inputs, args.hidden)
        print(f"  {inputs[0]}  {inputs[1]}           {truth}           {answer:6.2f}")
    print(f"  loss = {loss(weights, args.hidden):.4f}")
    print(f"  calcoli della rete durante l'addestramento: {used}")


if __name__ == "__main__":
    main()
