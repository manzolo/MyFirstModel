"""PyTorch 2 - the same network of lesson 13, written with PyTorch.

Usage: python lesson.py --check
       python lesson.py [--moves 3000] [--lr 2.0] [--seed 1]
"""
import argparse
import importlib.util
from pathlib import Path

import torch

STAIRS = [((0, 0), 0), ((0, 1), 1), ((1, 0), 1), ((1, 1), 0)]
INPUTS = torch.tensor([pair for pair, _ in STAIRS], dtype=torch.float64)
TRUTH = torch.tensor([[lamp] for _, lamp in STAIRS], dtype=torch.float64)


def our_lesson_13():
    """The file we wrote by hand, to compare with."""
    path = Path(__file__).resolve().parents[2] / "lessons" / "13-backprop" / "lesson.py"
    spec = importlib.util.spec_from_file_location("lesson_13", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def build_network(weights):
    """Two neurons, then one: the network of the staircase light, starting from the given nine weights."""
    network = torch.nn.Sequential(
        torch.nn.Linear(2, 2), torch.nn.Sigmoid(),
        torch.nn.Linear(2, 1), torch.nn.Sigmoid(),
    ).double()
    with torch.no_grad():
        network[0].weight[:] = torch.tensor([weights[0:2], weights[3:5]], dtype=torch.float64)
        network[0].bias[:] = torch.tensor([weights[2], weights[5]], dtype=torch.float64)
        network[2].weight[:] = torch.tensor([weights[6:8]], dtype=torch.float64)
        network[2].bias[:] = torch.tensor([weights[8]], dtype=torch.float64)
    return network


def slopes_by_pytorch(network):
    """backward() is backpropagation. Slopes come back in the order of our list of nine."""
    network.zero_grad()
    loss = ((network(INPUTS) - TRUTH) ** 2).mean()
    loss.backward()
    first, last = network[0], network[2]
    return [*first.weight.grad[0].tolist(), first.bias.grad[0].item(),
            *first.weight.grad[1].tolist(), first.bias.grad[1].item(),
            *last.weight.grad[0].tolist(), last.bias.grad[0].item()]


def train(network, moves, lr):
    optimizer = torch.optim.SGD(network.parameters(), lr=lr)
    for _ in range(moves):
        optimizer.zero_grad()                              # forget the old slopes
        loss = ((network(INPUTS) - TRUTH) ** 2).mean()     # model and loss
        loss.backward()                                    # slopes
        optimizer.step()                                   # move
    return ((network(INPUTS) - TRUTH) ** 2).mean().item()


def main(argv=None):
    parser = argparse.ArgumentParser(description="La rete della luce delle scale, in PyTorch.")
    parser.add_argument("--check", action="store_true", help="confronta le pendenze con quelle fatte a mano")
    parser.add_argument("--moves", type=int, default=3000, help="quante mosse fare (3000)")
    parser.add_argument("--lr", type=float, default=2.0, help="learning rate (2.0)")
    parser.add_argument("--seed", type=int, default=1, help="seme della partenza a caso (1)")
    args = parser.parse_args(argv)
    if args.moves < 0 or args.lr <= 0:
        parser.error("--moves non può essere negativo e --lr deve essere maggiore di 0")

    ours = our_lesson_13()
    weights = ours.random_weights(2, args.seed)
    network = build_network(weights)
    if args.check:
        by_hand = ours.slopes_by_backprop(weights, 2)
        by_pytorch = slopes_by_pytorch(network)
        print("   peso   fatte a mano    con PyTorch")
        for i, (a, b) in enumerate(zip(by_hand, by_pytorch), 1):
            print(f"   {i:4d}   {a:+.9f}   {b:+.9f}")
        same = max(abs(a - b) for a, b in zip(by_hand, by_pytorch)) < 1e-12
        print("  sono le stesse pendenze" if same else "  attenzione: sono diverse")
        return
    loss = train(network, args.moves, args.lr)
    print(f"stessi pesi di partenza della lezione 13 (seme {args.seed}), {args.moves} mosse")
    print("  interruttori   lampadina   la rete dice")
    for (pair, lamp), answer in zip(STAIRS, network(INPUTS).flatten().tolist()):
        print(f"  {pair[0]}  {pair[1]}           {lamp}             {answer:.2f}")
    print(f"  loss = {loss:.4f}")


if __name__ == "__main__":
    main()
