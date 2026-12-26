# Lesson 05 · Training: the weight corrects itself

Chapter **Clay** · [🎬 video](../../../video/05-training.mp4) · [the code](lesson.py)

## Where we are

We have all the pieces: a model with one weight (01), a mark for the weight (02), and a way to know which direction is
better (04). But so far you have always been the one turning the knob. In this lesson **the computer turns it**.

## The idea

In the fog: feel the slope, take a step downhill. Feel the slope again, another step. Keep going until the ground is flat.

In numbers, one **move** is this:

```
new weight = old weight − a small piece of the slope
```

The **minus** is there to go the opposite way to the sign of the slope, as we saw in lesson 04. Let's make the first move by hand. The
weight is 0, its slope is −45.3, and the small piece is one hundredth: −0.453.

```
new weight = 0 − (−0.453) = 0 + 0.453 = 0.453
```

Taking away −0.453 is like adding 0.453: if someone takes a 5 euro debt off you, it is like having 5 more. So the weight
**grows**, and the loss **drops**, from 17.1 to 2.7. If the slope is positive we really do take away, and the weight shrinks.

And there is a gift. Far from the bottom the slope is large, so the moves are long. Near the bottom the slope is small, so
the moves get shorter **by themselves**. The weight slows down and stops where it should, without anyone telling it "that's
enough".

Repeating this move many times **is** training. There is nothing else.

## The code

```python
STEP_SIZE = 0.01

def train(weight, moves, step_size=STEP_SIZE):
    history = [(0, weight, loss(weight))]
    for move in range(1, moves + 1):
        weight = weight - step_size * slope(weight)
        history.append((move, weight, loss(weight)))
    return history
```

Only one line matters: `weight = weight - step_size * slope(weight)`. It is the move written above. `step_size` is the
"small piece": how much of the slope to use at each move. For now it is fixed at 0.01; the next lesson is all about that
number. `history` is only there to remember the way, so we can print it.

## Let's try

**Step 1.** Start from the most ignorant weight there is, zero, and let it go for 20 moves.

```
python3 en/lessons/05-training/lesson.py --start 0 --moves 20
```

<details><summary>What you should see</summary>

<!-- expected head=9 tail=2 -->
```
  move   0   weight =  0.0000   loss =  17.1075  █████████████████
  move   1   weight =  0.4530   loss =   2.7429  ███
  move   2   weight =  0.6342   loss =   0.4445
  move   3   weight =  0.7067   loss =   0.0768
  move   4   weight =  0.7357   loss =   0.0180
  move   5   weight =  0.7473   loss =   0.0085
  move   6   weight =  0.7519   loss =   0.0070
  move   7   weight =  0.7538   loss =   0.0068
  move   8   weight =  0.7545   loss =   0.0068
  ...
  move  19   weight =  0.7550   loss =   0.0068
  move  20   weight =  0.7550   loss =   0.0068
```

Look at the weight column: 0, then 0.45, then 0.63, 0.70… and it stops at **0.755**. It is the same bottom you found in
lesson 03 by trying 38 weights. This time nobody looked at the valley: the weight **grew** by itself from 0 to 0.755, while
the loss **dropped** almost to zero. And look at the moves: the first is 0.45 long, the fifth 0.01. They get shorter by themselves.
</details>

**Step 2.** What if it started from the other side of the valley? Try 1.5.

```
python3 en/lessons/05-training/lesson.py --start 1.5 --moves 20
```

<details><summary>What you should see</summary>

<!-- expected head=6 tail=2 -->
```
  move   0   weight =  1.5000   loss =  16.6575  █████████████████
  move   1   weight =  1.0530   loss =   2.6709  ███
  move   2   weight =  0.8742   loss =   0.4330
  move   3   weight =  0.8027   loss =   0.0750
  move   4   weight =  0.7741   loss =   0.0177
  move   5   weight =  0.7626   loss =   0.0085
  ...
  move  19   weight =  0.7550   loss =   0.0068
  move  20   weight =  0.7550   loss =   0.0068
```

This time the weight **shrinks**, and it reaches the same point: 0.755. Wherever it starts, the slope takes it to the
bottom.
</details>

**Step 3.** How many moves does it really take? Try 5.

```
python3 en/lessons/05-training/lesson.py --start 0 --moves 5
```

<details><summary>What you should see</summary>

<!-- expected -->
```
  move   0   weight =  0.0000   loss =  17.1075  █████████████████
  move   1   weight =  0.4530   loss =   2.7429  ███
  move   2   weight =  0.6342   loss =   0.4445
  move   3   weight =  0.7067   loss =   0.0768
  move   4   weight =  0.7357   loss =   0.0180
  move   5   weight =  0.7473   loss =   0.0085
```

After 5 moves it is at 0.747: close, but not there yet. Training "more" simply means making more moves.
</details>

One thing to know, true for all the lessons: **every time you press Run, it starts again from scratch**. The program does not
remember the weights it found last time. Twice 5 moves does not make 10 moves.

## What you have seen

- The computer found the right weight by itself, starting from zero.
- It did so by repeating a single move: a small step against the slope.
- In this valley, which has only one bottom, you get to the same place wherever you start.

## The new words

- **Training**: repeating that move until the loss stops going down. Training an enormous model is the very same line, on
  billions of weights at a time.
- **Gradient descent**: the technical name of this method.
- **Move** (usually called a *step* or an *iteration*): one correction of the weights.

## Done when…

You have seen the weight reach 0.755 starting both from 0 and from 1.5.

← [Lesson 04](../04-slope/README.md) · → [Lesson 06 · The length of the move](../06-learning-rate/README.md)
