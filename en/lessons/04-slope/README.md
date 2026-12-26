# Lesson 04 · The slope

Chapter **Clay** · [🎬 video](../../../video/04-slope.mp4) · [the code](lesson.py)

## Where we are

We know that the loss is a valley and that the best weight is at the bottom (lesson 03). We also know that looking at the
whole valley is impossible when there are many weights. We need a way to go down **without seeing it**.

## The idea

Imagine you are in the mountains, at night, in the fog. You can't see the bottom of the valley. But one thing you can feel
perfectly well, with your feet: **which way the ground goes down**, and how steep it is. And that is enough: take a step
downhill, feel again, take another step.

With numbers we do the same. From any weight:

1. I move the weight **a hair to the left** and work out the loss;
2. I move it **a hair to the right** and work out the loss;
3. I compare the two.

If the loss is lower on the right, the ground goes down to the right: the weight must **grow**. If it is lower on the left,
the weight must **shrink**. If they are equal, I am at the bottom.

![The loss of every weight draws a valley. Two arrows show which way the ground goes down.](slope.svg)

Be careful not to mix up two different numbers. If you change one the other changes too, but not always in the same direction. The **weight** is the knob, and in the picture it grows going
right; the **loss** is the mark, and in the picture it drops going down. What we want to bring down is the loss.

The **slope** is a number that always answers the same question: **"if I increase the weight by a hair, does the loss go up or
down?"**

- **Minus** sign: the loss goes **down**. That is what we want, so the weight must be **increased**.
- **Plus** sign: the loss goes **up**. That is the wrong way, so the weight must be **decreased**.

So the minus sign does **not** mean "decrease the weight". It talks about the loss, not about the weight. The weight always goes
the **opposite** way to the sign.

The size, whatever the sign, tells how steep it is: −15 is steeper than −3, and close to zero it is almost flat.

In a simple valley like ours, steep also means "far from the bottom" and flat means "almost there". But be careful: the
slope only tells you about the ground **under your feet**. In more complicated networks, which we will see in the Wall
chapter, you can find a flat stretch far from the best point too.

## The code

```python
NUDGE = 0.001  # "a hair": how far we move the weight to feel the ground

def slope(weight):
    return (loss(weight + NUDGE) - loss(weight - NUDGE)) / (2 * NUDGE)
```

The loss a hair to the right, minus the loss a hair to the left: if it is lower on the right, the result is negative. Then we
divide by the distance between the two points (two hairs). To know which way to go, **two** calculations of the loss are enough, not sixteen.

## Let's try

**Step 1.** The slope under weight 0.5.

```
python3 en/lessons/04-slope/lesson.py --weight 0.5
```

<details><summary>What you should see</summary>

<!-- expected -->
```
weight = 0.5   loss = 1.9575
  a hair to the left  (weight 0.499): loss = 1.9728
  a hair to the right (weight 0.501): loss = 1.9422
  slope = -15.300
  if the weight grows, the loss drops: the weight must grow
```

Look at the two numbers separately. The weight goes from 0.499 to 0.501: it **grows**. The loss goes from 1.9728 to 1.9422: it
**drops**. That is why the slope has a minus sign, and why the weight must grow: the bottom is on the side of the bigger weights.
</details>

**Step 2.** Make a bet before you press: under weight 1.0, will the slope have a plus sign or a minus sign?

```
python3 en/lessons/04-slope/lesson.py --weight 1.0
```

<details><summary>What you should see</summary>

<!-- expected -->
```
weight = 1.0   loss = 1.8075
  a hair to the left  (weight 0.999): loss = 1.7928
  a hair to the right (weight 1.001): loss = 1.8222
  slope = +14.700
  if the weight grows, the loss rises: the weight must shrink
```

Plus: if the weight grows, the loss goes up. We are on the other side of the valley, and to bring the loss down the weight must
shrink.
</details>

**Step 3.** Let's get closer to the bottom: 0.7.

```
python3 en/lessons/04-slope/lesson.py --weight 0.7
```

<details><summary>What you should see</summary>

<!-- expected -->
```
weight = 0.7   loss = 0.0975
  a hair to the left  (weight 0.699): loss = 0.1008
  a hair to the right (weight 0.701): loss = 0.0942
  slope = -3.300
  if the weight grows, the loss drops: the weight must grow
```

Minus again, so the weight must still grow. But the ground is much less steep: −3.3 instead of −15.3. **The closer you are to
the bottom, the closer the slope is to zero.** Keep this in mind: in the next lesson it does almost all the work.
</details>

**Step 4.** And right at the bottom, at 0.755?

```
python3 en/lessons/04-slope/lesson.py --weight 0.755
```

<details><summary>What you should see</summary>

<!-- expected -->
```
weight = 0.755   loss = 0.0067
  a hair to the left  (weight 0.754): loss = 0.0068
  a hair to the right (weight 0.756): loss = 0.0068
  slope = +0.000
  it is flat: you are at the bottom of the valley
```

Flat: on the right and on the left the loss is the same. In this valley it means we have arrived.
</details>

## What you have seen

- From any weight you can know which side the bottom is on, without seeing the valley.
- The sign of the slope tells what the **loss** does if the weight grows. The weight goes the opposite way to the sign.
- The size tells how steep it is right where you are.
- At the bottom the slope is zero.

## The new words

- **Slope**: how much the loss changes, divided by how far I moved the weight. It says how steep the ground is at that
  point, and which way.
- **Gradient**: the name used when there are many weights. It is the list of the slopes, one per weight: it tells each of
  them "you grow" or "you shrink", and how much it matters. With a single weight, gradient and slope are the same thing.

## Done when…

You can answer this one: at weight 1.2 the slope is +26.7. Must the weight be increased or decreased, and what will the loss do?

<details><summary>The answer</summary>

**Decreased**. The plus sign says that increasing the weight makes the loss go up: so we go the other way, and the loss drops.
</details>

← [Lesson 03](../03-valley/README.md) · → [Lesson 05 · Training](../05-training/README.md)
