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

The number that sums all this up is called the **slope**: the difference between the two losses, divided by the distance
between the two points. It has a **sign** and a **size**:

- **minus** sign: going right means downhill → the weight must grow;
- **plus** sign: going right means uphill → the weight must shrink;
- **large** number: steep ground;
- number **close to zero**: almost flat ground.

In a simple valley like ours, steep also means "far from the bottom" and flat means "almost there". But be careful: the
slope only tells you about the ground **under your feet**. In more complicated networks, which we will see in the Wall
chapter, you can find a flat stretch far from the best point too.

## The code

```python
NUDGE = 0.001  # "a hair": how far we move the weight to feel the ground

def slope(weight):
    return (loss(weight + NUDGE) - loss(weight - NUDGE)) / (2 * NUDGE)
```

The loss a hair to the right, minus the loss a hair to the left, divided by the distance between the two points (two
hairs). To know which way to go, **two** calculations of the loss are enough, not sixteen.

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
  going right means downhill: the weight must grow
```

A hair to the right the loss is lower (1.9422 against 1.9728): the ground goes down to the right. The slope is negative and
large: we are far from the bottom, and the bottom is on the side of the bigger weights.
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
  going right means uphill: the weight must shrink
```

Plus: we are on the other side of the valley, and to go down the weight must shrink.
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
  going right means downhill: the weight must grow
```

Still to the right, but much less steep: −3.3 instead of −15.3. **The closer you are to the bottom, the smaller the
slope.** Keep this in mind: in the next lesson it does almost all the work.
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
- The sign of the slope gives the direction, the size tells how steep it is right where you are.
- At the bottom the slope is zero.

## The new words

- **Slope**: how much the loss changes, divided by how far I moved the weight. It says how steep the ground is at that
  point, and which way.
- **Gradient**: the name used when there are many weights. It is the list of the slopes, one per weight: it tells each of
  them "you grow" or "you shrink", and how much it matters. With a single weight, gradient and slope are the same thing.

## Done when…

Given any weight, you can tell from the sign of the slope whether it must grow or shrink.

← [Lesson 03](../03-valley/README.md) · → [Lesson 05 · Training](../05-training/README.md)
