"""Lesson 02 - the loss: one number that says how wrong the model is.

Usage: python3 lesson.py [--weight 0.5]
"""
import argparse

WALKS = [(2, 1.5), (4, 3.1), (6, 4.4), (8, 6.1)]


def predict(weight, steps):
    return weight * steps


# --- new in this lesson -----------------------------------------------------

def loss(weight, data=WALKS):
    """Average of the squared mistakes."""
    total = 0.0
    for steps, km in data:
        mistake = predict(weight, steps) - km
        total += mistake * mistake
    return total / len(data)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Measure how wrong a weight is.")
    parser.add_argument("--weight", type=float, default=0.5, help="the weight to try (0.5 if you don't say)")
    args = parser.parse_args(argv)

    print(f"weight = {args.weight}")
    print("     thousands   true     model   mistake       squared")
    total = 0.0
    for steps, km in WALKS:
        guess = predict(args.weight, steps)
        mistake = guess - km
        total += mistake * mistake
        print(f"  {steps:12d}   {km:4.2f}   {guess:7.2f}   {mistake:+7.2f}   {mistake * mistake:11.4f}")
    print(f"  {'sum of the squares':>44}   {total:11.4f}")
    print(f"  {'divided by 4 = the loss':>44}   {loss(args.weight):11.4f}")


if __name__ == "__main__":
    main()
