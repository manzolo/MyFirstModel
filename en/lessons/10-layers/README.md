# Lesson 10 · One neuron is not enough

Chapter **Wall** · [🎬 video](../../../video/10-layers.mp4) · [the code](lesson.py)

## Where we are

The neuron of lesson 09 learned the switches in series and the ones in parallel. It looks as if it could learn anything. It can't:
there is a circuit you may well have at home that a single neuron **cannot** learn. Let's see why, and what the way out is.

## The idea

The **staircase light**: one switch at the bottom, one at the top. The lamp is on when the two switches are in **different**
positions; if you set them the same, it goes off.

| switch 1 | switch 2 | lamp |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

Why can't a neuron do it? Let's draw the four combinations as dots, yellow if the lamp is on:

![Three panels with the four positions of the two switches. In series and in parallel one straight line separates on from off; for the staircase light it cannot.](one-line.svg)

Careful: this picture is not the valley. Here the two sides are the **two switches**, and each dot is a combination.

Where does the line come from? The neuron makes its weighted sum. If it is positive, the sigmoid answers more than 0.5: "yes". If it is
negative, it answers less than 0.5: "no". In between are the points where the sum is zero, and those points all lie on a **straight line**: it
is the border between yes and no. Changing the weights and the bias only means moving the line, or tilting it.

For series and parallel one line is enough. For the staircase light it isn't: the two yellow dots are at opposite corners, and no straight
line separates them from the white ones.

How would an electrician solve it? In pieces. "The lamp is on if **at least one** is closed, but **not both**." These are two questions a
neuron can handle (the first is the parallel circuit, the second is the series one!), plus a third that combines them.

So let's use **three neurons**: two look at the switches and answer the two questions; the third does not look at the switches, it looks
at **the answers of the first two**.

![Two switches feed two neurons in the first layer, which feed one final neuron.](layers.svg)

Neurons working side by side form a **layer**. Several layers one after the other form a **neural network**. That is all it is: neurons
looking at the answers of other neurons.

In this lesson **I** chose the weights of the three neurons, by hand, to show that such a network *can* do the staircase light. In the next
one it will find them by itself.

## The code

```python
AT_LEAST_ONE = ([10, 10], -5)    # says yes if at least one switch is closed
BOTH = ([10, 10], -15)           # says yes only if both are closed
FINAL = ([10, -10], -5)          # yes if "at least one" says yes and "both" says no

def network(inputs):
    hidden = [neuron(AT_LEAST_ONE[0], AT_LEAST_ONE[1], inputs),
              neuron(BOTH[0], BOTH[1], inputs)]
    return neuron(FINAL[0], FINAL[1], hidden), hidden
```

Each line at the top is a neuron: its two weights and its bias. `network` first computes the two neurons of the first layer (`hidden`), then
feeds **their answers** to the final neuron. The neuron is still the one of lesson 09.

## Let's try

**Step 1.** First the single neuron, trained for 2000 moves on the staircase light.

```
python3 en/lessons/10-layers/lesson.py --single
```

<details><summary>What you should see</summary>

<!-- expected -->
```
a single neuron, after 2000 training moves
  switches       lamp        the neuron says
  0  0           0             0.50
  0  1           1             0.50
  1  0           1             0.50
  1  1           0             0.50
  loss = 0.2500   (never below 0.25: it says “no idea” to everything)
```

It answers 0.50 to everything: "no idea". It is not a matter of moves or of learning rate: it is the best a straight line can do with those
four dots. The loss stays stuck at 0.25.
</details>

**Step 2.** Now the network of three neurons, with the weights chosen by hand.

```
python3 en/lessons/10-layers/lesson.py
```

<details><summary>What you should see</summary>

<!-- expected -->
```
three neurons in two layers, weights chosen by hand
  switches       lamp        the network says
  0  0           0             0.01
  0  1           1             0.99
  1  0           1             0.99
  1  1           0             0.01
```

0.01 – 0.99 – 0.99 – 0.01: the staircase light, correct. Three neurons together do what a single one cannot.
</details>

**Step 3.** Let's look inside: what do the two neurons of the first layer say?

```
python3 en/lessons/10-layers/lesson.py --inside
```

<details><summary>What you should see</summary>

<!-- expected -->
```
three neurons in two layers, weights chosen by hand
  switches       any closed?   both closed?   network says   lamp
  0  0             0.01          0.00           0.01        0
  0  1             0.99          0.01           0.99        1
  1  0             0.99          0.01           0.99        1
  1  1             1.00          0.99           0.01        0
```

Read the last row, the one with both closed: "any closed?" says yes (1.00), but "both closed?" says yes too (0.99), and the final neuron concludes:
off. The first layer has **turned the problem** into an easier one, which the final neuron can solve.
</details>

## What you have seen

- A single neuron can draw a straight line, and some problems can't be split by one line.
- Several neurons in layers can do it: the first layer prepares, the second decides.
- A neural network is this: neurons that take as input the answers of other neurons.

## The new words

- **Layer**: a group of neurons looking at the same inputs.
- **Hidden layer**: a layer in the middle: nobody sees its answers from outside, they are only used by the next layer.
- **Neural network**: neurons organised in layers, one after the other.
- **XOR**: the name computer scientists give to the staircase light circuit ("one or the other, but not both"). It is the classic example of
  what a single neuron cannot do.

## Done when…

You can explain, looking at the table of step 3, why the network answers "off" when both switches are closed.

← [Lesson 09](../09-activation/README.md) · → [Lesson 11 · The network learns by itself](../11-learning-layers/README.md)
