# Lesson 11 · The network learns by itself

Chapter **Wall** · [🎬 video](../../../video/11-learning-layers.mp4) · [the code](lesson.py)

## Where we are

In lesson 10 a network of three neurons did the staircase light, but I had written its weights. With three neurons you can. With three
million you can't. Now the network **finds those weights by itself**, with the same method as in the Clay chapter.

## The idea

Let's count the network's knobs: the two neurons of the first layer have two weights and a bias each (six numbers), the final neuron another two
weights and a bias (three). **Nine numbers** in all: six weights and three biases, which the program calls all "weights" for short.

To train it we need no new idea:

1. the loss is always the same: how wrong the network is on the four examples;
2. for each of the nine numbers we measure the slope, moving it by a hair;
3. we correct all nine, each against its own slope;
4. we repeat.

There is only one novelty, and it is the starting point. So far we started from zero. Here we can't: if the two neurons of the first layer start
out identical, they receive the same corrections and **stay identical forever**, like twins copying each other. To let them become different we
start from **random numbers**.

For a computer "random" means a sequence that starts from a number called a **seed**. Same seed, same numbers: so an experiment can be repeated
exactly. Different seed, different start.

## The code

```python
def network(weights, inputs, hidden_count, activation=sigmoid):
    hidden = []
    for h in range(hidden_count):
        w1, w2, b = weights[3 * h: 3 * h + 3]
        hidden.append(activation(w1 * inputs[0] + w2 * inputs[1] + b))
    total = weights[-1]
    for h in range(hidden_count):
        total += weights[3 * hidden_count + h] * hidden[h]
    return activation(total)
```

All the weights of the network live in **a single list**, in a row. With two neurons in the first layer the places are these (Python starts
counting from 0):

| places | who they belong to |
|---|---|
| 0, 1, 2 | first neuron: two weights and the bias |
| 3, 4, 5 | second neuron: two weights and the bias |
| 6, 7 | final neuron: one weight for each of the two neurons |
| 8 | final neuron: the bias |

`weights[3 * h: 3 * h + 3]` means "the three places of neuron `h`"; `weights[-1]` means "the last in the list", that is, the final bias. The first
loop computes the neurons of the first layer, the second makes the weighted sum of the final neuron. Keeping the weights in a row is handy for the
slopes, which are the usual trick repeated for every number in the list:

```python
def slopes(weights, hidden_count, activation=sigmoid):
    result = []
    for i in range(len(weights)):
        up, down = list(weights), list(weights)
        up[i] += NUDGE
        down[i] -= NUDGE
        result.append((loss(up, hidden_count, activation) - loss(down, hidden_count, activation)) / (2 * NUDGE))
    return result
```

## Let's try

**Step 1.** Nine random weights, three thousand moves.

```
python3 en/lessons/11-learning-layers/lesson.py --seed 1
```

<details><summary>What you should see</summary>

<!-- expected -->
```
network with 2 hidden neurons: 9 weights, seed 1, learning rate 2
  move     0   loss = 0.2597  ███████████████████████████████
  move   500   loss = 0.2468  ██████████████████████████████
  move  1000   loss = 0.0055  █
  move  1500   loss = 0.0019
  move  2000   loss = 0.0011
  move  2500   loss = 0.0008
  move  3000   loss = 0.0006
  switches       lamp        the network says
  0  0           0             0.02
  0  1           1             0.98
  1  0           1             0.97
  1  1           0             0.02
  it has learned
```

Look at the loss: for the first 500 moves it seems stuck around 0.25, the "no idea" of lesson 10. Then, all of a sudden, it collapses. The network has
found by itself a combination of weights that does the staircase light.

The answers are right, like those of lesson 10, but **inside** the neurons are not necessarily asking the same questions. "At least one?" and "both?" were our
choice. Here we gave it only the right final answer, and it organised itself in its own way.
</details>

**Step 2.** Change the start: seed 2.

```
python3 en/lessons/11-learning-layers/lesson.py --seed 2
```

<details><summary>What you should see</summary>

<!-- expected -->
```
network with 2 hidden neurons: 9 weights, seed 2, learning rate 2
  move     0   loss = 0.2512  ██████████████████████████████
  move   500   loss = 0.1330  ████████████████
  move  1000   loss = 0.1277  ███████████████
  move  1500   loss = 0.1266  ███████████████
  move  2000   loss = 0.1261  ███████████████
  move  2500   loss = 0.1259  ███████████████
  move  3000   loss = 0.1257  ███████████████
  switches       lamp        the network says
  0  0           0             0.02
  0  1           1             0.50
  1  0           1             0.98
  1  1           0             0.50
  it has not learned (try another --seed, or --hidden 3)
```

This time **it doesn't make it**. Same method, same examples, but after 3000 moves two answers out of four are still "no idea", and the loss hardly
moves any more. With many knobs the landscape is no longer a single valley: there are almost flat plateaus, and hollows that are not the lowest point,
and from some starts you end up in them.
</details>

**Step 3.** A remedy: a slightly bigger network, with one more neuron in the first layer.

```
python3 en/lessons/11-learning-layers/lesson.py --seed 2 --hidden 3
```

<details><summary>What you should see</summary>

<!-- expected -->
```
network with 3 hidden neurons: 13 weights, seed 2, learning rate 2
  move     0   loss = 0.2562  ███████████████████████████████
  move   500   loss = 0.0152  ██
  move  1000   loss = 0.0033
  move  1500   loss = 0.0017
  move  2000   loss = 0.0012
  move  2500   loss = 0.0009
  move  3000   loss = 0.0007
  switches       lamp        the network says
  0  0           0             0.01
  0  1           1             0.97
  1  0           1             0.97
  1  1           0             0.03
  it has learned
```

With three neurons (13 weights instead of 9) it learns. A network a bit bigger than strictly necessary usually finds a way down more easily.
</details>

**Step 4.** And do we really need the activation? Let's take it away from every neuron.

```
python3 en/lessons/11-learning-layers/lesson.py --seed 1 --activation none
```

<details><summary>What you should see</summary>

<!-- expected -->
```
network with 2 hidden neurons: 9 weights, seed 1, learning rate 0.05
  move     0   loss = 2.1745  ████████████████████████████████████████
  move   500   loss = 0.2500  ██████████████████████████████
  move  1000   loss = 0.2500  ██████████████████████████████
  move  1500   loss = 0.2500  ██████████████████████████████
  move  2000   loss = 0.2500  ██████████████████████████████
  move  2500   loss = 0.2500  ██████████████████████████████
  move  3000   loss = 0.2500  ██████████████████████████████
  switches       lamp        the network says
  0  0           0             0.50
  0  1           1             0.50
  1  0           1             0.50
  1  1           0             0.50
  it has not learned (try another --seed, or --hidden 3)
```

The "no idea" is back: 0.50 to everything. Without activation, arranging neurons in layers **is useless**: a sum of sums is still a sum, that is, still a
straight line. It is the activation that lets the layers do something a single neuron cannot.
</details>

## What you have seen

- A network is trained like a single weight: loss, slopes, moves.
- We start from random weights, and the start matters: sometimes the descent gets stuck.
- More neurons help. The activation is indispensable.

## The new words

- **Initialisation**: the starting values of the weights, chosen at random.
- **Seed**: the number the random sequence starts from. Fixing it makes an experiment repeatable.
- **Local minimum**: a hollow that is not the lowest point. The descent can stop there, or slow down almost completely on a plateau.

## Done when…

You have found a seed, other than 1, with which the two-neuron network learns, and one with which it doesn't.

← [Lesson 10](../10-layers/README.md) · → [Lesson 12 · The blame goes backwards](../12-blame/README.md)
