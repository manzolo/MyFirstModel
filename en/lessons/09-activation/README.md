# Lesson 09 · Yes or no: the activation

Chapter **Brick** · [🎬 video](../../../video/09-activation.mp4) · [the code](lesson.py)

## Where we are

The neuron of lesson 08 answered with a **quantity**: so many euros. But a great many questions want another kind of answer:
**yes or no**. Is this email spam? Is there a cat in this photo? The neuron is missing one last piece to be able to answer like
that.

## The idea

Let's take the simplest "yes or no" there is: a lamp and two switches **in series**, one after the other on the same wire. The
lamp is on only if **both** are closed.

We write 1 for "switch closed" or "lamp on", 0 for "open" or "off". There are four examples, all the combinations:

| switch 1 | switch 2 | lamp |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

If we give these examples to the neuron as it is, it answers with any old number: 0.75, or −0.25. We could settle for that and
decide: "above 0.5 is a yes, below is a no". But an answer that always stays **between 0 and 1** is handier, to be read as a score
in favour of yes: 0.93 leans strongly towards yes, 0.06 strongly towards no, 0.5 is a "no idea". (A score, not a certainty: a model
can say 0.99 and be wrong.)

There is also a second reason, a more important one, which you will discover two lessons from now: without this piece, putting many
neurons together would be useless.

To get that, after the weighted sum we add one last step: a function that **squashes** any number between 0 and 1. It is called the
**sigmoid**.

![The sigmoid: it squashes any sum between 0 and 1. Very negative sums give almost 0, very positive ones almost 1, zero gives 0.5.](sigmoid.svg)

A function placed at the output of the neuron is called an **activation function**. The complete neuron is: weighted sum, plus bias,
then activation.

## The code

```python
def sigmoid(total):
    total = max(-60.0, min(60.0, total))
    return 1 / (1 + math.exp(-total))

def neuron(weights, bias, inputs, activation=sigmoid):
    total = bias
    for w, x in zip(weights, inputs):
        total += w * x
    return activation(total) if activation else total
```

`sigmoid` is the curve in the picture: you don't need to remember the formula, only what it does (the first line trims huge numbers,
where the answer is 0 or 1 anyway). `neuron` is the one of lesson 08, with a new last line: the total goes through the activation before
coming out.

## Let's try

**Step 1.** First **without** activation, to see the problem.

```
python3 en/lessons/09-activation/lesson.py --circuit series --activation none
```

<details><summary>What you should see</summary>

<!-- expected -->
```
two switches in series, activation: none, learning rate 0.1
  switches       lamp        the neuron says
  0  0           0            -0.25
  0  1           0             0.25
  1  0           0             0.25
  1  1           1             0.75
  w = [0.50, 0.50]   b = -0.25   loss = 0.0625
```

With both switches open it says −0.25; with both closed, 0.75. If we cut at 0.5 the answer would be right, but the numbers are
awkward: one is even negative, and 0.25 is not a very firm no.
</details>

**Step 2.** Now we add the sigmoid and **train the neuron from scratch**. It is not a touch-up of the answers above: at every move the weights
are corrected taking the curve into account too.

```
python3 en/lessons/09-activation/lesson.py --circuit series --activation sigmoid
```

<details><summary>What you should see</summary>

<!-- expected -->
```
two switches in series, activation: sigmoid, learning rate 1
  switches       lamp        the neuron says
  0  0           0             0.00
  0  1           0             0.06
  1  0           0             0.06
  1  1           1             0.93
  w = [5.48, 5.48]   b = -8.31   loss = 0.0026
```

Now the answers are clear: 0.00 – 0.06 – 0.06 for the three combinations with the lamp off, **0.93** for the only one with the lamp
on. Look at the weights: they are different from those of step 1. Each switch is worth 5.48, and the bias is −8.31. Let's do the sums:

- one switch alone: 5.48 − 8.31 = −2.83. The sum is negative, and the sigmoid squashes it to 0.06: **off**;
- both: 5.48 + 5.48 − 8.31 = 2.65. The sum is positive, and the sigmoid takes it to 0.93: **on**.

The neuron has learned that **it takes both**.
</details>

**Step 3.** Same neuron, another circuit: two switches **in parallel**. Closing one is enough.

```
python3 en/lessons/09-activation/lesson.py --circuit parallel --activation sigmoid
```

<details><summary>What you should see</summary>

<!-- expected -->
```
two switches in parallel, activation: sigmoid, learning rate 1
  switches       lamp        the neuron says
  0  0           0             0.06
  0  1           1             0.97
  1  0           1             0.97
  1  1           1             1.00
  w = [6.18, 6.18]   b = -2.84   loss = 0.0013
```

It learns this one too. The weights are similar to before, but the bias is much less negative (−2.8): now a single switch is enough to
make the sum positive. **The very same neuron**, with different weights, does two different circuits. What a neuron does is all in its
weights.
</details>

## What you have seen

- The sigmoid brings the neuron's sum between 0 and 1: above 0.5 we read it as yes, below as no.
- It is a score, not a guarantee.
- If you change the examples, the same neuron learns different rules.

## The new words

- **Activation function**: the function a neuron applies to its sum before answering.
- **Sigmoid**: an activation that squashes everything between 0 and 1. There are others (we will meet one later on); the idea is always
  this.
- **Classification**: answering with a category (yes/no, cat/dog) instead of a quantity.

## Done when…

You can say, looking at the weights and the bias of step 2, why a single switch does not turn the lamp on.

## End of the Brick chapter

You have the brick: a neuron with its weights, its bias and its activation, that learns from examples. In the next chapter, **Wall**, you
will discover that there are things a single brick cannot do, and that the solution is to put several together.

← [Lesson 08](../08-neuron/README.md) · → [Lesson 10 · One neuron is not enough](../10-layers/README.md)
