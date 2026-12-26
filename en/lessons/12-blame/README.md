# Lesson 12 · The blame goes backwards

Chapter **Wall** · [🎬 video](../../../video/12-blame.mp4) · [the code](lesson.py)

## Where we are

The network of lesson 11 learned by itself. But to find the slopes we used nudging: for **every** weight, we move it a hair one way, a hair the other
way, and each time we compute everything again. With nine weights you can. A real model has billions: **a single move** would take billions of complete
recalculations. Nothing would ever get trained that way.

We need a way to get all the slopes **with a single calculation**. We build it in two lessons: here on a single neuron, in the next one on the network.

## The idea

Back to the neuron of lesson 09 (switches in series). The question is always the one from lesson 04, once per weight: **"if I increase it by a hair, how much
does the loss change?"** So far we answered by trying. Now we get there with a calculation.

But a weight does not touch the loss directly. It changes the **sum**, the sum changes the **answer**, and the answer changes the **loss**:

```
weight → sum → answer → loss
```

It is a row of gears. If the first turns the second twice as fast, and the second turns the third three times as fast, from the first to the third it is
2 × 3 = 6 times. So: we find how much each gear counts, and **we multiply**. We start from the end, from the loss, and walk **backwards**.

Let's do it with a real example: the first switch is closed (1), the second open (0), so the lamp is off and the right answer is 0. The neuron, with weights that
are still wrong, answers 0.6457.

**Stage 1: from the loss to the answer.** The loss is the square of the mistake, and for squares there is a very handy rule: **the slope of the square is twice
the number**. Try it: 0.60 squared is 0.3600; 0.61 squared is 0.3721. The number went up by 0.01, the square by about 0.012: about 1.2 times as much, that is,
twice 0.60. Then we divide by 4, because the loss is the average of four examples. Here: `2 × 0.6457 ÷ 4 ≈ 0.3228`.

**Stage 2: through the sigmoid.** The sigmoid is steep in the middle and flat at the ends (look at the curve in lesson 09). Here too there is a ready-made rule: its
slope is `answer × (1 − answer)`. Here: `0.6457 × 0.3543 ≈ 0.2288`. It is the second gear, so we multiply: `0.3228 × 0.2288 ≈ 0.0739`.

**Stage 3: from the sum to the weights.** Each weight enters the sum multiplied by its input, so the last gear **is the input**. The first switch is 1:
`0.0739 × 1 = 0.0739`. The second is 0: `0.0739 × 0 = 0`. In this example its weight counts for nothing: even if you change it, the sum stays the same. The bias enters the
sum as it is: 0.0739.

These are the three slopes for this example, rounded: 0.07 – 0 – 0.07. We do the same for the other three examples, add them up, and we have the real slopes: the same ones we
found by nudging, but computing the neuron only once per example.

The number that travels back we will call **blame**, but it is only a nickname: it says how much the loss would change if that piece increased by a hair. It is not a cake to cut into slices: the first weight
and the bias get 0.07 **each**. And it has a sign, like every slope: plus means "this weight must shrink", minus "it must grow".

## The code

```python
def slopes_by_formula(weights, bias):
    slope_w, slope_b = [0.0, 0.0], 0.0
    for inputs, truth in SERIES:
        answer = neuron(weights, bias, inputs)
        blame = 2 * (answer - truth) / len(SERIES)   # 1. how much this answer is off
        blame = blame * answer * (1 - answer)        # 2. back through the sigmoid
        slope_w[0] += blame * inputs[0]              # 3. each weight gets a share
        slope_w[1] += blame * inputs[1]              #    as big as its own input
        slope_b += blame                             #    (the bias always gets it all)
    return slope_w, slope_b
```

The numbered lines are the three stages above. `blame` is the number that walks backwards.

## Let's try

**Step 1.** A single example, stage by stage, with the real numbers.

```
python3 en/lessons/12-blame/lesson.py --one
```

<details><summary>What you should see</summary>

<!-- expected -->
```
example: switches 1 and 0, the right answer is 0
weights: w = [0.5, -0.3], b = 0.1
forward
  sum      = 0.5 x 1 + (-0.3) x 0 + 0.1 = 0.6000
  answer   = sigmoid(0.6000) = 0.6457
backward
  stage 1, from the loss:  2 x (0.6457 - 0) / 4 = 0.3228
  stage 2, the sigmoid:    0.3228 x 0.6457 x (1 - 0.6457) = 0.0739
  stage 3, to weight 1:    0.0739 x 1 = 0.0739
           to weight 2:    0.0739 x 0 = 0.0000
           to the bias:    0.0739
```

Going forward we compute the answer: 0.65 instead of 0. Coming back, the blame starts at 0.32 and going through the sigmoid it becomes 0.07. It arrives in full both at
weight 1 and at the bias. At weight 2 **zero** arrives, because its switch was open.
</details>

**Step 2.** The same for all four examples, added up. On the left the slopes found by nudging, on the right the ones from the formula.

```
python3 en/lessons/12-blame/lesson.py --check
```

<details><summary>What you should see</summary>

<!-- expected -->
```
slopes with the weights w = [0.5, -0.3], b = 0.1
               by nudging   by the formula
  weight 1      +0.021842        +0.021842
  weight 2      +0.003696        +0.003696
  bias          +0.143013        +0.143013
  neuron computed: 24 times by nudging, 4 by the formula
```

They match in every printed digit. But look at the last line: by nudging, the neuron was computed 24 times; with the formula 4, once per example.
</details>

**Step 3.** Let's train the neuron using the formula.

```
python3 en/lessons/12-blame/lesson.py --method formula
```

<details><summary>What you should see</summary>

<!-- expected -->
```
two switches in series, slopes by the formula, 2000 moves
  switches       lamp        the neuron says
  0  0           0             0.00
  0  1           0             0.06
  1  0           0             0.06
  1  1           1             0.93
  w = [5.48, 5.48]   b = -8.31
  times the neuron was computed during training: 8000
```

The same weights as in lesson 09 (5.48 – 5.48 – −8.31) and the same answers, computing the neuron 8000 times.
</details>

**Step 4.** And the same training by nudging.

```
python3 en/lessons/12-blame/lesson.py --method nudge
```

<details><summary>What you should see</summary>

<!-- expected -->
```
two switches in series, slopes by nudging, 2000 moves
  switches       lamp        the neuron says
  0  0           0             0.00
  0  1           0             0.06
  1  0           0             0.06
  1  1           1             0.93
  w = [5.48, 5.48]   b = -8.31
  times the neuron was computed during training: 48000
```

Same result, but 48000 calculations: six times as many. And here there are only three parameters: nudging takes two recalculations **for every parameter**, and the
more parameters there are, the wider the gap.
</details>

## What you have seen

- The slope of every weight can be computed by walking backwards from the error, instead of by nudging.
- The two ways give the same numbers: one is for working, the other for checking.
- The formula does not have to compute everything twice for every weight: one trip forward and one back per example is enough.

## The new words

- **Derivative**: the mathematical name for the slope at one exact point. Moving the weight by a hair gives an excellent estimate of it; the formulas of this lesson give it
  exactly.
- **Chain rule**: the principle used here. If the error goes through several stages one after the other (weight → sum → sigmoid → answer → loss), the total slope is the
  **product** of the slopes of each stage.

## Done when…

Looking at step 1, you can say why weight 2 gets zero blame.

← [Lesson 11](../11-learning-layers/README.md) · → [Lesson 13 · Backpropagation](../13-backprop/README.md)
