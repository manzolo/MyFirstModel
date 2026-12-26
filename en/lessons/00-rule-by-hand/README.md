# Lesson 00 · What we are about to build

Chapter **Before we start** · [🎬 video](../../../video/00-rule-by-hand.mp4) · [the code](lesson.py)

## Where we are

At the beginning. You don't need to know anything about artificial intelligence, maths or programming: whatever we
need, we build here, one piece at a time. In this lesson there is no "model" yet, only a perfectly ordinary
program, to see **what changes** when we put something that learns in its place.

## The idea

An ordinary program works like this: a person knows the **rule** and writes it down. For example: "one of my steps
is 75 centimetres long, so 4000 steps are 3 kilometres". The computer just does the sum.

But there are many rules that **nobody knows how to write**. What is the rule for recognising a cat in a photo? For
carrying on a sentence in English? Nobody can write it out line by line.

So we turn the game around. Instead of giving the computer the rule, we give it **many examples with the right
answer** ("this photo is a cat", "this one isn't") and let it find the rule by itself.

![On the left a program: rule and data go in, answers come out. On the right a model: data and answers go in, the rule comes out.](program-vs-model.svg)

The rule found from the examples is called a **model**. The work of finding it is called **training**. ChatGPT,
Claude and the others are just this: enormous models, trained on an enormous number of examples.

We start from the smallest model there is: the step rule above, but **with nobody telling us how long the step
is**. The computer will find that out from four walks. Then, one piece at a time, we will get to a model that writes.

## How to use this page

- Every lesson has **numbered steps**. Each step has a box with an orange border: inside there is a command and the
  **▶ Run** button. Press it and the computer's answer appears below.
- The field next to the command holds the **values** to try, for example `--steps 4000`. You can change the number
  and press Run again, as many times as you like. You can't break anything.
- Under each step there is a closed box, **"What you should see"**. Try it yourself first, then open the box to
  compare and to read the explanation.
- The top right corner tells you whether **Python** is ready. Python is the language everything is written in: it
  runs inside this page, there is nothing to install.
- If you would rather watch, at the top of every lesson there is a **video** with the same steps. The voice is
  Italian and the video shows the Italian page; the subtitles and the transcript are in English.

## The code

You can skip it. But it is short, and all there is to understand is in these lines:

```python
STRIDE = 0.75  # metres per step: somebody measured it and typed it here

def kilometres(steps):
    return steps * STRIDE / 1000
```

`STRIDE` is the length of a step. `kilometres` is the rule: the steps, times the length of a step, divided by a
thousand to go from metres to kilometres. **The number 0.75 was typed by a person.** Keep an eye on it: from the next
lesson on, nobody will type it any more.

## Let's try

**Step 1.** Press Run: the program works out how many kilometres 4000 steps are.

```
python3 en/lessons/00-rule-by-hand/lesson.py --steps 4000
```

<details><summary>What you should see</summary>

<!-- expected -->
```
4000 steps are 3.00 km
(rule written by hand: one step = 0.75 metres)
```

Four thousand steps of 75 centimetres: three kilometres. The computer only did a multiplication, with the rule we
gave it.
</details>

**Step 2.** Change the number in the field (10000, for example) and press Run again.

```
python3 en/lessons/00-rule-by-hand/lesson.py --steps 10000
```

<details><summary>What you should see</summary>

<!-- expected -->
```
10000 steps are 7.50 km
(rule written by hand: one step = 0.75 metres)
```

The rule is always the same, only the input changes. This is an ordinary program: it learns nothing, it carries out
orders.
</details>

**Step 3.** Now the question that changes everything: what if we **didn't know** that a step is 75 centimetres? All we
would have is some walks already done, with steps and kilometres measured. Look at them.

```
python3 en/lessons/00-rule-by-hand/lesson.py --examples
```

<details><summary>What you should see</summary>

<!-- expected -->
```
Four measured walks (nobody told us how long a step is):
  2000 steps  ->  1.5 km
  4000 steps  ->  3.1 km
  6000 steps  ->  4.4 km
  8000 steps  ->  6.1 km
```

These are **examples**: for each one we know the input (the steps) and the right answer (the kilometres). Look
closely: they are not perfect. 2000 steps make 1.5 km, but 4000 don't make 3.0: they make 3.1. In real life steps are
not all the same. From the next lesson on, the computer will have to get the rule out of these.
</details>

## What you have seen

- An ordinary program: a person writes the rule, the computer carries it out.
- A model: the computer finds the rule, starting from examples with the right answer.
- Real examples are never perfect, and that is fine.

## The new words

- **Model**: a rule found by the computer from examples, instead of written by a person.
- **Training**: the work of finding that rule.
- **Examples**, or **data**: the cases whose right answer is already known.

## Done when…

You can say in your own words the difference between "writing the rule" and "having it found from the examples".

→ [Lesson 01 · A rule with a hole in it](../01-one-weight/README.md)
