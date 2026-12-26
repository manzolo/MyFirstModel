# At home, with PyTorch 1 · The workshop

Chapter **At home, with PyTorch** · [🎬 video](../../../video/pytorch-01-setup.mp4) · [the code](lesson.py)

## Where we are

In the Wall chapter you built a neural network with your bare hands: weights, loss, backpropagation, all written line by line. Now you know what is under the bonnet, and you can afford to use the
tools of the people who do this for a living.

This chapter is different from the others: **it does not run inside the page**, you do it on your own computer, from the terminal. If you can't or don't want to, follow it by reading: every "What you should
see" box holds what really came out on our computer.

## The idea

**PyTorch** is a library: a box of ready-made tools, free and open, for building neural networks with Python. It does two things that we did by hand:

- it computes all the slopes by itself (the backpropagation of lesson 13);
- it can do the sums on the **graphics card**, if there is one and if the program asks for it.

Why the graphics card? A network is made of multiplications and sums, a huge number of them and all alike. The processor is a skilled craftsman: it can do anything, a few things at a time. The graphics
card is a factory with thousands of simple workers: for video games they colour millions of dots together, here they do millions of multiplications together.

It is not compulsory: the whole chapter works with the processor alone. We will use the card for this race and for the last lesson; the small networks of the others are perfectly happy on the processor.

## Setting up the workshop

**If you are only watching, skip to the race below**: you don't have to install anything.

If you want to try, you need two things: Python already installed, and the folder of this project (`MyFirstModel`) on your PC. The commands are typed in the **terminal**, the window where you type instead of
pressing buttons. And you type them from inside `MyFirstModel`, the one containing `lessons` and `pytorch`: that is "the repo folder".

You do this only once, from the repo folder. The first command creates a separate room for the tools (it is called a **virtual environment** and lives in the `.venv` folder), so the rest of the computer is
left alone. The second puts PyTorch in it: it is a few gigabytes, so be patient.

```
python3 -m venv .venv
.venv/bin/pip install torch numpy
```

On Windows, open PowerShell in the repo folder and use these two commands; in the steps below, write `.venv\Scripts\python` instead of `.venv/bin/python`.

```
py -m venv .venv
.venv\Scripts\python -m pip install torch numpy
```

If one day you want to remove everything, just delete the `.venv` folder.

## Let's try

**Step 1.** A race: multiplying two huge tables of numbers, first with the processor and then with the graphics card.

```
.venv/bin/python en/pytorch/01-setup/lesson.py
```

<details><summary>What you should see</summary>

<!-- expected -->
```
PyTorch 2.16.0+cu132
multiplying two tables of 6000 x 6000 numbers
  processor:        655.61 milliseconds
  graphics card:     19.07 milliseconds
                 (NVIDIA GeForce RTX 3080 Ti)
  the graphics card is 34.4 times faster
```

Your times will be different: they depend on the computer. If you don't have a suitable graphics card, the program says so and carries on.
</details>

**Step 2.** The same race with two tiny tables.

```
.venv/bin/python en/pytorch/01-setup/lesson.py --size 10
```

<details><summary>What you should see</summary>

<!-- expected -->
```
PyTorch 2.16.0+cu132
multiplying two tables of 10 x 10 numbers
  processor:          0.00 milliseconds
  graphics card:      0.04 milliseconds
                 (NVIDIA GeForce RTX 3080 Ti)
  here the processor is 9.9 times faster
```

This time the processor wins. Starting up the factory for a hundred numbers costs more than doing them by hand.
</details>

## What you have seen

- PyTorch is installed, in a room of its own.
- The graphics card is extremely fast on big sums, and useless on small ones.

## The new words

- **PyTorch**: an open library for building and training neural networks.
- **Library**: code already written by others, to be used in your own programs.
- **GPU**: the graphics card. It does a great many simple sums all together.
- **Virtual environment** (*venv*): a folder with the tools of one project, separate from the rest of the computer.

## Done when…

Step 1 prints the PyTorch version and at least one time.

← [Lesson 14](../../lessons/14-workbench/README.md) · → [2 · The same network](../02-same-network/README.md)
