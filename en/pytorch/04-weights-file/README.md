# At home, with PyTorch 4 · The weights file

Chapter **At home, with PyTorch** · [🎬 video](../../../video/pytorch-04-weights-file.mp4) · [the code](lesson.py)

## Where we are

So far, every time we ran it, the model was born again from zero and trained again. That is fine for playing, but a real model costs months of computer work: you train it **once** and then you use it. How do you keep what
it has learned?

## The idea

You have known since lesson 01: everything a model knows is in its weights. And weights are numbers. So all it takes is **writing them to a file**.

When you read that someone "released the weights" of a model, this is what it means: they put that file online. Whoever downloads it rebuilds the network with the same shape, pours the numbers in, and the model works
without training anything.

But the numbers alone are not enough. You also need the **shape of the network** (how many layers, how many neurons, which activation) and the way the inputs are prepared: here every dot goes from 0 to 1, and whoever uses the
model must do the same.

## Let's try

**Step 1.** Let's train the digits network and save its weights.

```
.venv/bin/python en/pytorch/04-weights-file/lesson.py --train
```

<details><summary>What you should see</summary>

<!-- expected -->
```
trained and saved: en/pytorch/out/digits.pt, 12 kB
```

Twelve kilobytes: less than a small photo. In there is everything the network has learned about digits.
</details>

**Step 2.** Let's look inside the file.

```
.venv/bin/python en/pytorch/04-weights-file/lesson.py --look
```

<details><summary>What you should see</summary>

<!-- expected -->
```
  0.weight    32 x 64    2048 numbers   the first is +0.0644
  0.bias      32           32 numbers   the first is -0.2124
  2.weight    10 x 32     320 numbers   the first is -2.1318
  2.bias      10           10 numbers   the first is -0.6197
  2410 numbers in all: that is everything the network knows
```

Numbers and nothing else. `0.weight` are the weights of the first layer: 32 neurons, 64 inputs each. No digits, no pictures, no written rules: just 2410 knobs in the right position.
</details>

**Step 3.** Let's use it, **without training**: ask it about one digit of the exam. Careful with the 7: it is the **number of the picture**, not the digit. In picture number 7 there is a **zero**, and that is what it has to answer.

```
.venv/bin/python en/pytorch/04-weights-file/lesson.py --ask 7
```

<details><summary>What you should see</summary>

<!-- expected -->
```
  |    ::%%**==    |
  |    %%@@%%@@..  |
  |  --@@::  --==  |
  |  ==%%    ::==  |
  |  --++    ::==  |
  |  ..%%    ==--  |
  |    %%##++@@..  |
  |    ..@@##--    |
  0   0.98  █████████████████████████████   <- the answer
  1   0.00
  2   0.03  █
  3   0.00
  4   0.00
  5   0.02  █
  6   0.03  █
  7   0.00
  8   0.01
  9   0.00
  it was a 0
```

It answers at once. This is what happens every time someone uses a ready-made model. Try other numbers, from 0 to 396.
</details>

## What you have seen

- A trained model is a file of numbers, plus the shape of the network.
- Training is expensive, using is very cheap.

## The new words

- **Weights file**: the learned numbers, saved. It often ends in `.pt` or `.safetensors`.
- **Inference**: using an already trained model to get an answer.
- **Open weights**: the file is public. A model is **fully** open only if the code and the data it was trained with are there too, as they are here.

A word of caution: a `.pt` file from a stranger can contain code, not just numbers. `weights_only=True` greatly reduces the risk but does not remove it; the `.safetensors` format was made on purpose to hold numbers and
nothing else. Here we only open files we made ourselves.

## Done when…

You can explain to someone what "they released the weights" means.

← [3 · Handwritten digits](../03-digits/README.md) · → [5 · A model that writes](../05-writer/README.md)
