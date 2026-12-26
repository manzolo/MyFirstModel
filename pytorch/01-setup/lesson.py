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
    parser = argparse.ArgumentParser(description="PyTorch c'è? E la scheda video?")
    parser.add_argument("--size", type=int, default=6000, help="lato delle tabelle da moltiplicare (6000)")
    args = parser.parse_args(argv)
    if not 1 <= args.size <= 10000:
        parser.error("--size: da 1 a 10000")

    print(f"PyTorch {torch.__version__}")
    print(f"moltiplico due tabelle da {args.size} x {args.size} numeri")
    cpu = race("cpu", args.size)
    print(f"  processore:    {cpu * 1000:9.2f} millesimi di secondo")
    if torch.cuda.is_available():
        gpu = race("cuda", args.size)
        print(f"  scheda video:  {gpu * 1000:9.2f} millesimi di secondo")
        print(f"                 ({torch.cuda.get_device_name(0)})")
        print(f"  la scheda video è {cpu / gpu:.1f} volte più veloce" if gpu < cpu
              else f"  qui il processore è {gpu / cpu:.1f} volte più veloce")
    else:
        print("  scheda video:  non c'è, o PyTorch non la vede. Va bene lo stesso: si usa il processore")


if __name__ == "__main__":
    main()
