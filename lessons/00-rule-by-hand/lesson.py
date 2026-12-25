"""Lesson 00 - a normal program: a person writes the rule.

Usage: python3 lesson.py [--steps 4000] [--examples]
"""
import argparse

STRIDE = 0.75  # metres per step: somebody measured it and typed it here

# Four walks somebody really did: (steps, kilometres).
WALKS = [(2000, 1.5), (4000, 3.1), (6000, 4.4), (8000, 6.1)]


def kilometres(steps):
    """The rule, written by hand."""
    return steps * STRIDE / 1000


def whole_number(text):
    value = int(text)
    if value < 0:
        raise argparse.ArgumentTypeError(f"non può essere negativo: {text}")
    return value


def main(argv=None):
    parser = argparse.ArgumentParser(description="Un programma normale: la regola la scrive una persona.")
    parser.add_argument("--steps", type=whole_number, default=4000, help="quanti passi (4000 se non lo dici)")
    parser.add_argument("--examples", action="store_true", help="mostra quattro camminate misurate")
    args = parser.parse_args(argv)

    if args.examples:
        print("Quattro camminate misurate (nessuno ci ha detto quanto è lungo il passo):")
        for steps, km in WALKS:
            print(f"  {steps} passi  ->  {km} km")
    else:
        print(f"{args.steps} passi sono {kilometres(args.steps):.2f} km")
        print(f"(regola scritta a mano: un passo = {STRIDE} metri)")


if __name__ == "__main__":
    main()
