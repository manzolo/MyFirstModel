"""Lesson 12 - the blame goes backwards: slopes from a formula, on one neuron.

Usage: python3 lesson.py [--check] [--method formula|nudge] [--moves 2000] [--lr 1.0]
"""
import argparse
import math

# Two switches in series: the lamp is on only if both are closed (as in lesson 09).
SERIES = [((0, 0), 0), ((0, 1), 0), ((1, 0), 0), ((1, 1), 1)]
NUDGE = 0.001
calls = 0  # how many times the neuron has been computed


def sigmoid(total):
    total = max(-60.0, min(60.0, total))
    return 1 / (1 + math.exp(-total))


def neuron(weights, bias, inputs):
    global calls
    calls += 1
    return sigmoid(weights[0] * inputs[0] + weights[1] * inputs[1] + bias)


def loss(weights, bias):
    total = 0.0
    for inputs, truth in SERIES:
        mistake = neuron(weights, bias, inputs) - truth
        total += mistake * mistake
    return total / len(SERIES)


def slopes_by_nudging(weights, bias):
    """The way we know: nudge each weight both ways and compute everything again."""
    slope_w = []
    for i in range(2):
        up, down = list(weights), list(weights)
        up[i] += NUDGE
        down[i] -= NUDGE
        slope_w.append((loss(up, bias) - loss(down, bias)) / (2 * NUDGE))
    slope_b = (loss(weights, bias + NUDGE) - loss(weights, bias - NUDGE)) / (2 * NUDGE)
    return slope_w, slope_b


# --- new in this lesson -----------------------------------------------------

def slopes_by_formula(weights, bias):
    """Compute the neuron once per example, then walk the blame backwards."""
    slope_w, slope_b = [0.0, 0.0], 0.0
    for inputs, truth in SERIES:
        answer = neuron(weights, bias, inputs)
        blame = 2 * (answer - truth) / len(SERIES)   # 1. how much this answer is off
        blame = blame * answer * (1 - answer)        # 2. back through the sigmoid
        slope_w[0] += blame * inputs[0]              # 3. each weight gets a share
        slope_w[1] += blame * inputs[1]              #    as big as its own input
        slope_b += blame                             #    (the bias always gets it all)
    return slope_w, slope_b


def train(method, moves, lr):
    weights, bias = [0.0, 0.0], 0.0
    for _ in range(moves):
        slope_w, slope_b = method(weights, bias)
        weights = [weights[i] - lr * slope_w[i] for i in range(2)]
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


def show_one_example():
    """The whole trip for one example, with its numbers."""
    weights, bias = [0.5, -0.3], 0.1
    inputs, truth = (1, 0), 0
    total = weights[0] * inputs[0] + weights[1] * inputs[1] + bias
    answer = sigmoid(total)
    start = 2 * (answer - truth) / len(SERIES)
    through = start * answer * (1 - answer)
    print("esempio: interruttori 1 e 0, la risposta giusta è 0")
    print("pesi: w = [0.5, -0.3], b = 0.1")
    print("andata")
    print(f"  somma    = 0.5 x 1 + (-0.3) x 0 + 0.1 = {total:.4f}")
    print(f"  risposta = sigmoide({total:.4f}) = {answer:.4f}")
    print("ritorno")
    print(f"  tappa 1, dalla loss:     2 x ({answer:.4f} - 0) / 4 = {start:.4f}")
    print(f"  tappa 2, la sigmoide:    {start:.4f} x {answer:.4f} x (1 - {answer:.4f}) = {through:.4f}")
    print(f"  tappa 3, al peso 1:      {through:.4f} x 1 = {through * inputs[0]:.4f}")
    print(f"           al peso 2:      {through:.4f} x 0 = {through * inputs[1]:.4f}")
    print(f"           al bias:        {through:.4f}")


def main(argv=None):
    global calls
    parser = argparse.ArgumentParser(description="Le pendenze con una formula, invece che a tentativi.")
    parser.add_argument("--one", action="store_true", help="il viaggio di un esempio solo, coi numeri")
    parser.add_argument("--check", action="store_true", help="confronta le pendenze dei due metodi, senza addestrare")
    parser.add_argument("--method", choices=["formula", "nudge"], default="formula", help="formula, o a tentativi (nudge)")
    parser.add_argument("--moves", type=whole_number, default=2000, help="quante mosse fare (2000)")
    parser.add_argument("--lr", type=positive_float, default=1.0, help="lunghezza della mossa (1.0)")
    args = parser.parse_args(argv)

    if args.one:
        show_one_example()
        return
    if args.check:
        weights, bias = [0.5, -0.3], 0.1
        calls = 0
        nudged_w, nudged_b = slopes_by_nudging(weights, bias)
        nudge_calls = calls
        calls = 0
        formula_w, formula_b = slopes_by_formula(weights, bias)
        formula_calls = calls
        print("pendenze con i pesi w = [0.5, -0.3], b = 0.1")
        print("              a tentativi   con la formula")
        print(f"  peso 1      {nudged_w[0]:+11.6f}   {formula_w[0]:+14.6f}")
        print(f"  peso 2      {nudged_w[1]:+11.6f}   {formula_w[1]:+14.6f}")
        print(f"  bias        {nudged_b:+11.6f}   {formula_b:+14.6f}")
        print(f"  calcoli del neurone: {nudge_calls} a tentativi, {formula_calls} con la formula")
        return

    calls = 0
    method = slopes_by_formula if args.method == "formula" else slopes_by_nudging
    weights, bias = train(method, args.moves, args.lr)
    used = calls
    name = "con la formula" if args.method == "formula" else "a tentativi"
    print(f"due interruttori in serie, pendenze {name}, {args.moves} mosse")
    print("  interruttori   lampadina   il neurone dice")
    for inputs, truth in SERIES:
        print(f"  {inputs[0]}  {inputs[1]}           {truth}           {neuron(weights, bias, inputs):6.2f}")
    print(f"  w = [{weights[0]:.2f}, {weights[1]:.2f}]   b = {bias:.2f}")
    print(f"  calcoli del neurone durante l'addestramento: {used}")


if __name__ == "__main__":
    main()
