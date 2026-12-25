"""Lesson 10 - one neuron is not enough: neurons in layers.

Usage: python3 lesson.py [--single] [--inside]
"""
import argparse
import math

# The staircase light: two switches, the lamp is on when they are in different positions.
STAIRS = [((0, 0), 0), ((0, 1), 1), ((1, 0), 1), ((1, 1), 0)]
NUDGE = 0.001


def sigmoid(total):
    total = max(-60.0, min(60.0, total))
    return 1 / (1 + math.exp(-total))


def neuron(weights, bias, inputs):
    total = bias
    for w, x in zip(weights, inputs):
        total += w * x
    return sigmoid(total)


# --- new in this lesson -----------------------------------------------------

# Three neurons, weights chosen by hand (nobody trained them).
AT_LEAST_ONE = ([10, 10], -5)    # says yes if at least one switch is closed
BOTH = ([10, 10], -15)           # says yes only if both are closed
FINAL = ([10, -10], -5)          # yes if "at least one" says yes and "both" says no


def network(inputs):
    """First layer: two neurons look at the switches. Second layer: one neuron looks at them."""
    hidden = [neuron(AT_LEAST_ONE[0], AT_LEAST_ONE[1], inputs),
              neuron(BOTH[0], BOTH[1], inputs)]
    return neuron(FINAL[0], FINAL[1], hidden), hidden


# --- one neuron alone, trained as in lesson 09, to watch it fail --------------

def loss(weights, bias):
    total = 0.0
    for inputs, truth in STAIRS:
        mistake = neuron(weights, bias, inputs) - truth
        total += mistake * mistake
    return total / len(STAIRS)


def train_single(moves=2000, lr=1.0):
    weights, bias = [0.3, -0.2], 0.1
    for _ in range(moves):
        slope_w = []
        for i in range(2):
            up, down = list(weights), list(weights)
            up[i] += NUDGE
            down[i] -= NUDGE
            slope_w.append((loss(up, bias) - loss(down, bias)) / (2 * NUDGE))
        slope_b = (loss(weights, bias + NUDGE) - loss(weights, bias - NUDGE)) / (2 * NUDGE)
        weights = [weights[i] - lr * slope_w[i] for i in range(2)]
        bias = bias - lr * slope_b
    return weights, bias


def main(argv=None):
    parser = argparse.ArgumentParser(description="La luce delle scale: un neurone solo non ce la fa, tre sì.")
    parser.add_argument("--single", action="store_true", help="prova con un neurone solo, addestrato")
    parser.add_argument("--inside", action="store_true", help="mostra cosa dicono i due neuroni del primo strato")
    args = parser.parse_args(argv)

    if args.single:
        weights, bias = train_single()
        print("un neurone solo, dopo 2000 mosse di addestramento")
        print("  interruttori   lampadina   il neurone dice")
        for inputs, truth in STAIRS:
            print(f"  {inputs[0]}  {inputs[1]}           {truth}           {neuron(weights, bias, inputs):6.2f}")
        print(f"  loss = {loss(weights, bias):.4f}   (non scende sotto 0.25: risponde «boh» a tutto)")
        return

    print("tre neuroni in due strati, pesi scelti a mano")
    if args.inside:
        print("  interruttori   almeno uno?   tutti e due?   la rete dice   lampadina")
        for inputs, truth in STAIRS:
            answer, hidden = network(inputs)
            print(f"  {inputs[0]}  {inputs[1]}           {hidden[0]:6.2f}        {hidden[1]:6.2f}         {answer:6.2f}        {truth}")
    else:
        print("  interruttori   lampadina   la rete dice")
        for inputs, truth in STAIRS:
            answer, _ = network(inputs)
            print(f"  {inputs[0]}  {inputs[1]}           {truth}           {answer:6.2f}")


if __name__ == "__main__":
    main()
