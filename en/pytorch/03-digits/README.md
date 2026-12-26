# At home, with PyTorch 3 · Handwritten digits, and the exam

Chapter **At home, with PyTorch** · [🎬 video](../../../video/pytorch-03-digits.mp4) · [the code](lesson.py)

## Where we are

So far we have had four examples, or seven. Now real data: almost 1800 digits handwritten by different people. In lesson 00 we said that nobody can write the rule for recognising a cat. Nor can anyone write the
one for recognising a 5.

## The idea

Each digit is a little square of 8 × 8 dots. Each dot becomes a number between 0 and 1, saying how dark it is. We read them one row after the other, like a book, and put them in a line: **64 numbers**. They are the
64 inputs: for the network a picture is just this.

The network is like the staircase one, only bigger: 64 inputs, 32 neurons in the first layer, and **ten final neurons**, one per digit. Each gives its score ("I think it's a 3", "I think it's an 8") and the
highest wins.

And how do we tell it the right answer? With ten numbers, one per neuron, in the order of the digits: 0, 1, 2, 3… For a 3 they are `0 0 0 1 0 0 0 0 0 0` (the 1 is in fourth place, because we start from zero): we ask the neuron of the 3 to get close to 1, and the other nine to stay close to 0. The loss is the
usual one: the average of the squared mistakes, over all ten answers. The loss is for correcting the weights; for us, to see how it is going, a simpler count matters: **how many it gets right out of a hundred**.

And there is a new idea, the most important of the chapter: **the exam**. If a student sees the exam questions beforehand, the mark doesn't tell whether they understood: they may have learned them by heart. With
networks it is the same. So we set 397 digits aside and **never** use them to correct the weights. In the end, that is the mark that counts.

## Let's try

**Step 1.** Let's look at the data. Always, before anything else.

```
.venv/bin/python en/pytorch/03-digits/lesson.py --show 3
```

<details><summary>What you should see</summary>

<!-- expected -->
```
this is a 6
  |      **%%      |
  |    ==%%**..    |
  |    @@....      |
  |  ..%%          |
  |  ::%%  --**..  |
  |  ..@@%%##**##  |
  |    **@@::--%%  |
  |      ++@@%%++  |
this is a 5
  |    **@@@@%%    |
  |  ::@@%%**==    |
  |  %%@@==        |
  |  ##@@@@%%..    |
  |  ..==++@@--    |
  |      ..@@--    |
  |    --##@@..    |
  |    ##@@--      |
this is a 5
  |  ..--**##      |
  |  %%%%**--      |
  |  **--          |
  |  **%%####--    |
  |  ..==--==%%==  |
  |          --##  |
  |    ....  ****  |
  |    --@@@@%%    |
```

Only a few dots, and some digits are hard to recognise even by eye.
</details>

**Step 2.** A network that hasn't studied: zero moves.

```
.venv/bin/python en/pytorch/03-digits/lesson.py --moves 0
```

<details><summary>What you should see</summary>

<!-- expected -->
```
network 64 -> 32 -> 10, 2410 weights, 0 moves
  digits studied:     140 right out of 1400   (10.0%)
  digits never seen:   41 right out of  397   (10.3%)
```

One in ten: it is guessing. This is the starting point to compare everything else with.
</details>

**Step 3.** Now 3000 moves on 1400 digits.

```
.venv/bin/python en/pytorch/03-digits/lesson.py
```

<details><summary>What you should see</summary>

<!-- expected -->
```
network 64 -> 32 -> 10, 2410 weights, 3000 moves
  digits studied:    1368 right out of 1400   (97.7%)
  digits never seen:  382 right out of  397   (96.2%)
```

More than 96 out of 100 right, on digits it has never seen. Nobody explained to it what a 5 looks like.
</details>

**Step 4.** And if we give it only 50 digits to study?

```
.venv/bin/python en/pytorch/03-digits/lesson.py --examples 50
```

<details><summary>What you should see</summary>

<!-- expected -->
```
network 64 -> 32 -> 10, 2410 weights, 3000 moves
  digits studied:      50 right out of   50   (100.0%)
  digits never seen:  317 right out of  397   (79.8%)
```

Look at the difference: 100% on the ones it studied, about 80% on the exam. It did understand something real (guessing would score 10), but a good part of it was learned **by heart**. If we had looked at the first
line only, we would have believed in a perfect model.
</details>

## What you have seen

- For a network, a picture is a list of numbers.
- The mark that counts is given on examples never used for studying.
- With few examples the network learns a lot by heart, and the exam shows it. More data usually helps more than any trick.

## The new words

- **Training set** and **test set**: the data you study on and the data of the exam.
- **Overfitting**: learning the examples by heart and doing badly on new ones.
- **Accuracy**: how many right answers out of a hundred.

## Done when…

You can explain why the "100%" of step 4, on its own, is not enough to say that the model is good.

The digits come from the *Optical Recognition of Handwritten Digits* collection (E. Alpaydin, C. Kaynak, UCI Machine Learning Repository, CC BY 4.0 licence), in the version distributed with scikit-learn.

← [2 · The same network](../02-same-network/README.md) · → [4 · The weights file](../04-weights-file/README.md)
