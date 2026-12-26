"""PyTorch 1 - is everything there? And what is a graphics card good for?

Usage: python lesson.py [--size 6000]
"""
import argparse
import time

import torch


def race(device, size, rounds=5):
    """Seconds to multiply two size x size tables of random numbers."""
    a = torch.rand(size, size, device=device)
    b = torch.rand(size, size, device=device)
    a @ b  # warm-up: the first one also pays for waking the device up
    if device == "cuda":
        torch.cuda.synchronize()
    start = time.perf_counter()
    for _ in range(rounds):
        a @ b
    if device == "cuda":
        torch.cuda.synchronize()  # the card works in the background: wait until it is really done
    return (time.perf_counter() - start) / rounds


def main(argv=None):
    parser = argparse.ArgumentParser(description="Is PyTorch there? And the graphics card?")
    parser.add_argument("--size", type=int, default=6000, help="side of the tables to multiply (6000)")
    args = parser.parse_args(argv)
    if not 1 <= args.size <= 10000:
        parser.error("--size: from 1 to 10000")

    print(f"PyTorch {torch.__version__}")
    print(f"multiplying two tables of {args.size} x {args.size} numbers")
    cpu = race("cpu", args.size)
    print(f"  processor:     {cpu * 1000:9.2f} milliseconds")
    if torch.cuda.is_available():
        gpu = race("cuda", args.size)
        print(f"  graphics card: {gpu * 1000:9.2f} milliseconds")
        print(f"                 ({torch.cuda.get_device_name(0)})")
        print(f"  the graphics card is {cpu / gpu:.1f} times faster" if gpu < cpu
              else f"  here the processor is {gpu / cpu:.1f} times faster")
    else:
        print("  graphics card: none, or PyTorch cannot see it. That is fine: the processor will do")


if __name__ == "__main__":
    main()
