# Lesson 01 · A rule with a hole in it

Chapter **Clay** · [🎬 video](../../../video/01-one-weight.mp4) · [the code](lesson.py)

## Where we are

In lesson 00 the rule was written by hand: one step = 0.75 metres. Now let's pretend we don't know that. All we have is
four measured walks, and we want the length of the step to come out of them.

## The idea

First, something to make life easier: from here on we count steps **in thousands**. We write 4 to say 4000 steps, so
the numbers stay small and the result comes out directly in kilometres.

Let's write the rule leaving **a hole** where the number we don't know should go:

```
kilometres = ? × thousands of steps
```

That question mark is a number we can turn like a knob. It is called a **weight**. The rule with its hole, all
together, is our **model**: the smallest possible one, with a single weight.

For now **we** turn the knob, by hand: we try a number and look at whether the model gets it right. It is
inconvenient on purpose. In the next lessons we will build, one piece at a time, the way to let the computer turn it.

Here are the four walks (the dots) and what the model says with two different weights (the lines):

![The four walks as dots, and two lines: the one for weight 0.5 passes below the dots, the one for weight 0.8 just above.](walks.svg)

Changing the weight means **tilting the line**. A good weight is one whose line passes closest to the dots. Notice that
the dots are not perfectly lined up: no straight line goes through all four.

## The code

```python
WALKS = [(2, 1.5), (4, 3.1), (6, 4.4), (8, 6.1)]

def predict(weight, steps):
    return weight * steps
```

`WALKS` are the examples: four pairs (thousands of steps, kilometres). `predict` is the model: it takes the weight and
the steps, and answers with the kilometres it thinks you walked. Everything else in the file is there for printing.

## Let's try

**Step 1.** Start from any weight: 0.5. For each walk you will see two bars: the true one, and what the model says.

```
python3 en/lessons/01-one-weight/lesson.py --weight 0.5
```

<details><summary>What you should see</summary>

<!-- expected -->
```
weight = 0.5
  2 thousand steps
    true      1.50 km  ████████
    model     1.00 km  █████   off by -0.50
  4 thousand steps
    true      3.10 km  ████████████████
    model     2.00 km  ██████████   off by -1.10
  6 thousand steps
    true      4.40 km  ██████████████████████
    model     3.00 km  ███████████████   off by -1.40
  8 thousand steps
    true      6.10 km  ██████████████████████████████
    model     4.00 km  ████████████████████   off by -2.10
```

The model's bar is always **shorter** than the true one: it says fewer kilometres than were walked. At the end of each
line you see how far off it is: always with a minus sign. The weight is too small.
</details>

**Step 2.** Try a bigger weight: 0.8.

```
python3 en/lessons/01-one-weight/lesson.py --weight 0.8
```

<details><summary>What you should see</summary>

<!-- expected -->
```
weight = 0.8
  2 thousand steps
    true      1.50 km  ████████
    model     1.60 km  ████████   off by +0.10
  4 thousand steps
    true      3.10 km  ████████████████
    model     3.20 km  ████████████████   off by +0.10
  6 thousand steps
    true      4.40 km  ██████████████████████
    model     4.80 km  ████████████████████████   off by +0.40
  8 thousand steps
    true      6.10 km  ██████████████████████████████
    model     6.40 km  ████████████████████████████████   off by +0.30
```

Much better: the bars are almost the same. But now the model is **too high** (plus sign): 0.8 is a bit too much.
</details>

**Step 3.** The right weight is between 0.5 and 0.8. Look for it yourself: change the number in the field and press Run,
until the bars look as equal as possible.

```
python3 en/lessons/01-one-weight/lesson.py --weight 0.7
```

<details><summary>What you should see</summary>

<!-- expected -->
```
weight = 0.7
  2 thousand steps
    true      1.50 km  ████████
    model     1.40 km  ███████   off by -0.10
  4 thousand steps
    true      3.10 km  ████████████████
    model     2.80 km  ██████████████   off by -0.30
  6 thousand steps
    true      4.40 km  ██████████████████████
    model     4.20 km  █████████████████████   off by -0.20
  8 thousand steps
    true      6.10 km  ██████████████████████████████
    model     5.60 km  ████████████████████████████   off by -0.50
```

With 0.7 it is slightly too low. If you keep trying you will find that the good weights are around 0.75. But you will
have noticed something: choosing **by eye** between 0.74 and 0.76, looking at eight bars, is hard. We need a way to give
a weight a mark. That is the next lesson.
</details>

## What you have seen

- A model is a rule with adjustable numbers inside. Ours has one.
- Changing the weight changes the model's answer. Some weights are better than others.
- "Better" means: the model's answers are closer to the true ones in the examples.

## The new words

- **Weight**: an adjustable number inside the model. When you hear "the weights of a model", these are the numbers they
  mean: everything the model has learned is in there.
- **Parameter**: the general name for an adjustable number. "A model with 7 billion parameters" has 7 billion knobs like
  this one. Ours has one.

## Done when…

You have found by hand a weight for which the model is off by less than half a kilometre on all four walks.

← [Lesson 00](../00-rule-by-hand/README.md) · → [Lesson 02 · How wrong is it?](../02-loss/README.md)
