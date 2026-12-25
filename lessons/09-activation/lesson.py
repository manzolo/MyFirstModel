"""Lesson 09 - the activation: turning a sum into a yes or a no.

Usage: python3 lesson.py [--circuit series|parallel] [--activation sigmoid|none] [--moves 2000] [--lr 1.0]
"""
import argparse
import math

# Two switches and a lamp. 1 = switch closed / lamp on, 0 = open / off.
CIRCUITS = {
    "series":   [((0, 0), 0), ((0, 1), 0), ((1, 0), 0), ((1, 1), 1)],  # lamp on only if both are closed
    "parallel": [((0, 0), 0), ((0, 1), 1), ((1, 0), 1), ((1, 1), 1)],  # lamp on if at least one is closed
}
NUDGE = 0.001


# --- new in this lesson -----------------------------------------------------

def sigmoid(total):
    """Squash any number into the range 0..1."""
    total = max(-60.0, min(60.0, total))  # beyond this the answer is 0 or 1 anyway
    return 1 / (1 + math.exp(-total))


def neuron(weights, bias, inputs, activation=sigmoid):
    total = bias
    for w, x in zip(weights, inputs):
        total += w * x
    return activation(total) if activation else total


# --- the rest is the training you already know --------------------------------

def loss(weights, bias, data, activation):
    total = 0.0
    for inputs, truth in data:
        mistake = neuron(weights, bias, inputs, activation) - truth
        total += mistake * mistake
    return total / len(data)


def slopes(weights, bias, data, activation):
    slope_w = []
    for i in range(len(weights)):
        up, down = list(weights), list(weights)
        up[i] += NUDGE
        down[i] -= NUDGE
        slope_w.append((loss(up, bias, data, activation) - loss(down, bias, data, activation)) / (2 * NUDGE))
    slope_b = (loss(weights, bias + NUDGE, data, activation) - loss(weights, bias - NUDGE, data, activation)) / (2 * NUDGE)
    return slope_w, slope_b


def train(data, activation, moves, lr):
    weights, bias = [0.0, 0.0], 0.0
    for _ in range(moves):
        slope_w, slope_b = slopes(weights, bias, data, activation)
        for i in range(len(weights)):
            weights[i] = weights[i] - lr * slope_w[i]
        bias = bias - lr * slope_b
    return weights, bias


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
    parser = argparse.ArgumentParser(description="Un neurone impara quando si accende la lampadina.")
    parser.add_argument("--circuit", choices=sorted(CIRCUITS), default="series", help="series = in serie, parallel = in parallelo")
    parser.add_argument("--activation", choices=["sigmoid", "none"], default="sigmoid", help="con o senza attivazione")
    parser.add_argument("--moves", type=whole_number, default=2000, help="quante mosse fare (2000)")
    parser.add_argument("--lr", type=positive_float, help="learning rate (1.0; senza attivazione 0.1)")
    args = parser.parse_args(argv)

    data = CIRCUITS[args.circuit]
    activation = sigmoid if args.activation == "sigmoid" else None
    lr = args.lr or (1.0 if activation else 0.1)  # without the squash, long moves blow up
    weights, bias = train(data, activation, args.moves, lr)

    name = "in serie" if args.circuit == "series" else "in parallelo"
    print(f"due interruttori {name}, attivazione: {'sigmoide' if activation else 'nessuna'}, learning rate {lr:g}")
    print("  interruttori   lampadina   il neurone dice")
    for inputs, truth in data:
        answer = neuron(weights, bias, inputs, activation)
        print(f"  {inputs[0]}  {inputs[1]}           {truth}           {answer:6.2f}")
    print(f"  w = [{weights[0]:.2f}, {weights[1]:.2f}]   b = {bias:.2f}   loss = {loss(weights, bias, data, activation):.4f}")


if __name__ == "__main__":
    main()
