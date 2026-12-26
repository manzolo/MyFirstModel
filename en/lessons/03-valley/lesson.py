"""Lesson 03 - the valley: the loss of many weights, side by side.

Usage: python3 lesson.py [--from 0] [--to 1.5] [--step 0.1]
       python3 lesson.py --how-many 3
"""
import argparse

WALKS = [(2, 1.5), (4, 3.1), (6, 4.4), (8, 6.1)]


def predict(weight, steps):
    return weight * steps


def loss(weight, data=WALKS):
    total = 0.0
    for steps, km in data:
        mistake = predict(weight, steps) - km
        total += mistake * mistake
    return total / len(data)


# --- new in this lesson -----------------------------------------------------

def scan(start, stop, step):
    """Try every weight from start to stop and remember its loss."""
    rows = []
    count = round((stop - start) / step) + 1
    for i in range(count):
        weight = round(start + i * step, 10)
        rows.append((weight, loss(weight)))
    return rows


def attempts(weights, values_each=16):
    """How many tries it takes to test every combination of many weights."""
    return values_each ** weights


def positive_float(text):
    value = float(text)
    if value <= 0:
        raise argparse.ArgumentTypeError(f"must be greater than 0: {text}")
    return value


def positive_whole(text):
    value = int(text)
    if value < 1:
        raise argparse.ArgumentTypeError(f"must be at least 1: {text}")
    return value


def main(argv=None):
    parser = argparse.ArgumentParser(description="Look at the loss of many weights in a row.")
    parser.add_argument("--from", dest="start", type=float, default=0.0, help="first weight (0 if you don't say)")
    parser.add_argument("--to", dest="stop", type=float, default=1.5, help="last weight (1.5)")
    parser.add_argument("--step", type=positive_float, default=0.1, help="distance from one weight to the next (0.1)")
    parser.add_argument("--how-many", type=positive_whole, help="how many attempts it takes with this many weights")
    args = parser.parse_args(argv)

    if args.how_many:
        text = str(attempts(args.how_many))
        if 2 <= args.how_many <= 4:
            text = " x ".join(["16"] * args.how_many) + f" = {text}"
        if len(text) > 30:
            text = f"a number with {len(text)} digits"
        print(f"16 values to try for each of {args.how_many} weights")
        print(f"attempts needed: {text}")
        return
    if args.stop <= args.start:
        parser.error("--to must be greater than --from")
    if (args.stop - args.start) / args.step > 200:
        parser.error("too many rows: widen --step or narrow the range")

    rows = scan(args.start, args.stop, args.step)
    highest = max(value for _, value in rows)
    lowest = min(rows, key=lambda row: row[1])
    for weight, value in rows:
        strip = "█" * round(28 * value / highest)
        mark = "   <- the lowest" if (weight, value) == lowest else ""
        print(f"  weight {weight:<6g} loss {value:8.4f}  {strip}{mark}")


if __name__ == "__main__":
    main()
