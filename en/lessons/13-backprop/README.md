# Lesson 13 · Backpropagation

Chapter **Wall** · [🎬 video](../../../video/13-backprop.mp4) · [the code](lesson.py)

## Where we are

In lesson 12 you saw that the slope of every weight of **one neuron** can be computed by sending the blame for the error backwards. Now we do the same on the
**network** of lesson 11. There is only one new step: the blame has to cross a layer.

## The idea

The network works in two phases.

**Forward.** The switches enter the neurons of the first layer, their answers enter the final neuron, the answer comes out. Along the way we **write down all the
answers in between**: we will need them.

**Backward.** We start from the error on the final answer.

- For the **final neuron** it is lesson 12, exactly. Its inputs, here, are the answers of the first layer.
- Then the new stage: going from the final neuron to a **neuron of the first layer**. It is one more gear in the row, and it counts as much as **the weight that joins
  them**: `blame of the final neuron × weight that joins them`. Large weight: that neuron counted a lot, and lots of blame comes back to it. Weight close to zero: almost none.
  Negative weight: it was pushing the other way, and the blame **changes sign**.
- Once there, the blame does what it knows how to do: it goes through that neuron's sigmoid, and reaches its weights multiplied by its inputs, the switches.

Careful not to mix up two numbers: the **weight** is the knob as it is now, and here we only read it; the **slope** is what we are computing. The weights are corrected
afterwards, all together, at the end of the trip.

![One arrow goes forward to compute the answer, one goes back to share out the blame.](backprop.svg)

With numbers. The blame of the final neuron, already through its sigmoid, is 0.04. The weight joining it to neuron A is −2: going back it becomes 0.04 × −2 = −0.08. Neuron A
had answered 0.5, so its sigmoid multiplies by 0.5 × 0.5 = 0.25: that leaves −0.02. If its inputs were 1 and 0, the first weight gets −0.02, the second 0, the bias −0.02.

It is called **backpropagation**: propagating (the error) backwards. With more layers it repeats: the blame goes from one layer to the previous one, through the weights that join
them. Just one addition: if a neuron is listened to by **several** neurons of the next layer, several blames come back to it, one per connection, and they are **added up**. One
trip forward and one back, and you have **all** the slopes, even if there are billions.

This is the reason why neural networks can really be trained.

## The code

```python
def slopes_by_backprop(weights, hidden_count):
    result = [0.0] * len(weights)
    final = 3 * hidden_count
    for inputs, truth in STAIRS:
        answer, hidden = network(weights, inputs, hidden_count)

        blame = 2 * (answer - truth) / len(STAIRS) * answer * (1 - answer)
        result[-1] += blame
        for h in range(hidden_count):
            result[final + h] += blame * hidden[h]

            blame_h = blame * weights[final + h] * hidden[h] * (1 - hidden[h])
            result[3 * h] += blame_h * inputs[0]
            result[3 * h + 1] += blame_h * inputs[1]
            result[3 * h + 2] += blame_h
    return result
```

`network(...)` is the trip forward: it returns the answer and what the neurons of the first layer said (`hidden`). `blame` is the blame of the final neuron, as in lesson 12.
`blame_h` is the new line: the blame of neuron `h` of the first layer, that is, the final one's, times the weight that joins them (`weights[final + h]`), through its own sigmoid.
The last three lines share it between its two weights and its bias.

## Let's try

**Step 1.** The check: the nine slopes of the network, in the two ways.

```
python3 en/lessons/13-backprop/lesson.py --check
```

<details><summary>What you should see</summary>

<!-- expected -->
```
the 9 slopes of the network, starting weights from seed 1
 weight    by nudging   backpropagation
      1     -0.002075         -0.002075
      2     -0.000358         -0.000358
      3     -0.002268         -0.002268
      4     -0.003377         -0.003377
      5     -0.003850         -0.003850
      6     -0.006266         -0.006266
      7     -0.026011         -0.026011
      8     -0.018523         -0.018523
      9     -0.045467         -0.045467
  largest difference: 0.000000014
  network computed: 72 times by nudging, 4 by backpropagation
```

The two columns match in every printed digit: the largest difference is a few billionths, because nudging is an estimate. By nudging, the network was computed 72 times; with
backpropagation, 4.
</details>

**Step 2.** Let's train the network with backpropagation.

```
python3 en/lessons/13-backprop/lesson.py --method backprop
```

<details><summary>What you should see</summary>

<!-- expected -->
```
2 neurons in the first layer, 9 weights, 3000 moves
slopes: backpropagation
  switches       lamp        the network says
  0  0           0             0.02
  0  1           1             0.98
  1  0           1             0.97
  1  1           0             0.02
  loss = 0.0006
  times the network was computed during training: 12000
```

The staircase light, learned as in lesson 11, with 12000 calculations of the network.
</details>

**Step 3.** The same training by nudging.

```
python3 en/lessons/13-backprop/lesson.py --method nudge
```

<details><summary>What you should see</summary>

<!-- expected -->
```
2 neurons in the first layer, 9 weights, 3000 moves
slopes: by nudging
  switches       lamp        the network says
  0  0           0             0.02
  0  1           1             0.98
  1  0           1             0.97
  1  1           0             0.02
  loss = 0.0006
  times the network was computed during training: 216000
```

Same answers, 216000 calculations: eighteen times as many.
</details>

**Step 4.** Now a bigger network: eight neurons in the first layer, 33 weights. First with backpropagation…

```
python3 en/lessons/13-backprop/lesson.py --hidden 8 --method backprop
```

<details><summary>What you should see</summary>

<!-- expected -->
```
8 neurons in the first layer, 33 weights, 3000 moves
slopes: backpropagation
  switches       lamp        the network says
  0  0           0             0.02
  0  1           1             0.98
  1  0           1             0.98
  1  1           0             0.02
  loss = 0.0004
  times the network was computed during training: 12000
```

Still 12000 trips forward, one per example at each move, even though the weights have almost quadrupled. Careful: each trip is now a bit longer, because the network is bigger. What
does **not** grow is the number of trips.
</details>

**Step 5.** …and then by nudging. It takes a few seconds: you can feel it.

```
python3 en/lessons/13-backprop/lesson.py --hidden 8 --method nudge
```

<details><summary>What you should see</summary>

<!-- expected -->
```
8 neurons in the first layer, 33 weights, 3000 moves
slopes: by nudging
  switches       lamp        the network says
  0  0           0             0.02
  0  1           1             0.98
  1  0           1             0.98
  1  1           0             0.02
  loss = 0.0004
  times the network was computed during training: 792000
```

792000 trips forward, sixty-six times as many, for the same result. Here the number of trips grows with the weights: two for each weight, for each example, at each move. With 33
weights it is a wait of a few seconds. With a billion weights it would never end.
</details>

## What you have seen

- In a network, the blame for the error goes from one layer to the previous one through the weights that join them.
- One trip forward and one back give all the slopes.
- A bigger network costs more per trip, but the trips are always one forward and one back. By nudging it would take two for every weight: that is why, without backpropagation, big
  networks could not be trained.

## The new words

- **Backpropagation**: computing all the slopes of a network by sending the error backwards, layer by layer.
- **Forward pass** and **backward pass**: the trip forward (computing the answer) and the one back (sharing out the blame).
- **Gradient check**: the check you made in step 1, comparing backpropagation with the slopes found by nudging. A good habit for anyone writing a network by hand.

## Done when…

You can say why a neuron of the first layer, joined to the final one by a weight close to zero, gets little blame.

← [Lesson 12](../12-blame/README.md) · → [Lesson 14 · Put the pieces back together](../14-workbench/README.md)
