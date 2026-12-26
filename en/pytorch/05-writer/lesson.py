"""PyTorch 5 - a small model that writes, letter by letter.

Usage: python lesson.py --train [--moves 2400]      writes en/pytorch/out/writer.pt
       python lesson.py --next "C'era una vol"
       python lesson.py --write 300 [--start "Pinocchio "] [--temperature 0.6] [--seed 1]
"""
import argparse
import textwrap
import time
from pathlib import Path

import torch

HERE = Path(__file__).resolve().parent
TEXT = HERE.parents[2] / "pytorch" / "data" / "pinocchio.txt"
WEIGHTS = HERE.parent / "out" / "writer.pt"
CONTEXT = 16   # how many letters the network sees before guessing the next one
LETTER = 24    # numbers that describe one letter
HIDDEN = 512


def load_text():
    text = TEXT.read_text(encoding="utf-8")
    return text, sorted(set(text))


def examples(numbers):
    """Every stretch of CONTEXT letters, and the letter that comes right after it."""
    stretches = numbers.unfold(0, CONTEXT + 1, 1)
    return stretches[:, :CONTEXT], stretches[:, CONTEXT]


class Writer(torch.nn.Module):
    def __init__(self, letters):
        super().__init__()
        self.table = torch.nn.Embedding(letters, LETTER)              # letter -> LETTER numbers
        self.layers = torch.nn.Sequential(
            torch.nn.Linear(CONTEXT * LETTER, HIDDEN), torch.nn.ReLU(),
            torch.nn.Linear(HIDDEN, letters),                         # one score per possible letter
        )

    def forward(self, stretch):
        return self.layers(self.table(stretch).flatten(1))


def train(model, study, exam, moves, device, say=print):
    optimizer = torch.optim.Adam(model.parameters(), lr=0.001)
    x, y = [t.to(device) for t in examples(study)]
    exam_x, exam_y = [t.to(device) for t in examples(exam)]
    dice = torch.Generator(device=device).manual_seed(1)
    guess = torch.nn.functional.cross_entropy
    for move in range(moves + 1):
        if move % max(1, moves // 6) == 0:
            with torch.no_grad():
                scores = model(exam_x)
                loss, right = guess(scores, exam_y).item(), (scores.argmax(1) == exam_y).float().mean().item()
            say(f"  move {move:6d}   loss = {loss:.3f}   guessed {100 * right:4.1f} out of 100")
        if move == moves:
            break
        some = torch.randint(len(x), (512,), device=device, generator=dice)   # 512 examples at a time
        optimizer.zero_grad()
        guess(model(x[some]), y[some]).backward()
        optimizer.step()


def chances(model, letters, text, temperature=1.0):
    """How likely each letter is to come next, after this text."""
    known = [letters.index(c) for c in text]
    stretch = ([letters.index("\n")] * CONTEXT + known)[-CONTEXT:]
    with torch.no_grad():
        scores = model(torch.tensor([stretch]))[0]
    return torch.softmax(scores / temperature, dim=0)


def write(model, letters, start, count, temperature, seed):
    dice = torch.Generator().manual_seed(seed)
    text = start
    for _ in range(count):
        text += letters[torch.multinomial(chances(model, letters, text, temperature), 1, generator=dice).item()]
    return text


def main(argv=None):
    parser = argparse.ArgumentParser(description="A small model that writes.")
    what = parser.add_mutually_exclusive_group(required=True)
    what.add_argument("--train", action="store_true", help="study Pinocchio and save the weights")
    what.add_argument("--next", metavar="TEXT", help="which letter comes next?")
    what.add_argument("--write", type=int, metavar="N", help="write N letters")
    parser.add_argument("--moves", type=int, default=2400, help="how many moves to make (2400)")
    parser.add_argument("--start", default="Pinocchio ", help="how the text begins")
    parser.add_argument("--temperature", type=float, default=0.6, help="how daring to be (0.6)")
    parser.add_argument("--seed", type=int, default=1, help="seed of the dice (1)")
    args = parser.parse_args(argv)
    if args.moves < 1 or args.temperature <= 0 or (args.write is not None and not 1 <= args.write <= 5000):
        parser.error("--moves at least 1, --temperature greater than 0, --write from 1 to 5000")

    if args.train:
        text, letters = load_text()
        torch.manual_seed(1)
        model = Writer(len(letters))
        device = "cuda" if torch.cuda.is_available() else "cpu"
        numbers = torch.tensor([letters.index(c) for c in text])
        cut = len(numbers) * 9 // 10   # the last tenth of the book is the exam
        print(f"{len(text)} letters, {len(letters)} different; {sum(p.numel() for p in model.parameters())} weights; "
              f"running on the {'graphics card' if device == 'cuda' else 'processor'}")
        print("the exam: the pages it never studies")
        start = time.perf_counter()
        train(model.to(device), numbers[:cut], numbers[cut:], args.moves, device)
        WEIGHTS.parent.mkdir(exist_ok=True)
        torch.save({"letters": letters, "weights": model.cpu().state_dict()}, WEIGHTS)
        print(f"  {time.perf_counter() - start:.0f} seconds; weights saved in en/pytorch/out/{WEIGHTS.name}, "
              f"{WEIGHTS.stat().st_size / 1e6:.1f} MB")
        return
    if not WEIGHTS.exists():
        parser.error("there is no weights file yet: run --train first")
    saved = torch.load(WEIGHTS, weights_only=True)
    letters = saved["letters"]     # the book is no longer needed: the alphabet travels with the weights
    unknown = sorted(set(args.next if args.next is not None else args.start) - set(letters))
    if unknown:
        parser.error(f"the model does not know these characters, they are not in the book: {' '.join(unknown)}")
    model = Writer(len(letters))
    model.load_state_dict(saved["weights"])
    if args.next is not None:
        likely = torch.topk(chances(model, letters, args.next), 5)
        print(f"after “{args.next}” the model expects:")
        for chance, i in zip(likely.values.tolist(), likely.indices.tolist()):
            name = {" ": "space", "\n": "newline"}.get(letters[i], letters[i])
            print(f"  {name:7s} {100 * chance:5.1f}%  {'█' * round(chance * 40)}")
        return
    for line in write(model, letters, args.start, args.write, args.temperature, args.seed).split("\n"):
        print(textwrap.fill(line, 66))


if __name__ == "__main__":
    main()
