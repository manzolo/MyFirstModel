# Lesson 03 · The valley

Chapter **Clay** · [🎬 video](../../../video/03-valley.mp4) · [the code](lesson.py)

## Where we are

We have a model with one weight (lesson 01) and a mark for every weight, the loss (lesson 02). So far you have tried
weights one at a time. Now we look at them **all together**, to see what shape the problem has.

## The idea

Let's take many weights in a row, from 0 to 1.5, and work out the loss of each one. If we draw the result, this is what we
get:

![The loss of every weight draws a valley: high at the sides, with its bottom at 0.755.](valley.svg)

A **valley**. At the sides the loss is high (weights too small or too big), in the middle there is a point where it is as
low as it can be. Everything people mean by "training a model" is **getting to the bottom of this valley**.

We already have one way to find it: try them all and keep the best. With a single weight it works, and in the first three
steps that is just what we do. In the last three we ask what would happen if the weights were two, then three, then ten.

## The code

```python
def scan(start, stop, step):
    rows = []
    count = round((stop - start) / step) + 1
    for i in range(count):
        weight = round(start + i * step, 10)
        rows.append((weight, loss(weight)))
    return rows
```

Start from `start`, go forward by `step` at a time up to `stop`, and for every weight write down its loss. Nothing new: it
is the loss of lesson 02, worked out many times in a row.

## Let's try

**Step 1.** The whole valley: sixteen weights from 0 to 1.5.

```
python3 en/lessons/03-valley/lesson.py --from 0 --to 1.5 --step 0.1
```

<details><summary>What you should see</summary>

<!-- expected -->
```
  weight 0      loss  17.1075  ████████████████████████████
  weight 0.1    loss  12.8775  █████████████████████
  weight 0.2    loss   9.2475  ███████████████
  weight 0.3    loss   6.2175  ██████████
  weight 0.4    loss   3.7875  ██████
  weight 0.5    loss   1.9575  ███
  weight 0.6    loss   0.7275  █
  weight 0.7    loss   0.0975
  weight 0.8    loss   0.0675     <- the lowest
  weight 0.9    loss   0.6375  █
  weight 1      loss   1.8075  ███
  weight 1.1    loss   3.5775  ██████
  weight 1.2    loss   5.9475  ██████████
  weight 1.3    loss   8.9175  ███████████████
  weight 1.4    loss  12.4875  ████████████████████
  weight 1.5    loss  16.6575  ███████████████████████████
```

Each row is a weight; the bar is as long as its loss. Tilt your head to the left: it is the valley of the picture. The
lowest of the sixteen is 0.8. But the real bottom could be between one row and the next.
</details>

**Step 2.** Let's get closer: look only between 0.7 and 0.8, in tiny steps of 0.01.

```
python3 en/lessons/03-valley/lesson.py --from 0.7 --to 0.8 --step 0.01
```

<details><summary>What you should see</summary>

<!-- expected -->
```
  weight 0.7    loss   0.0975  ████████████████████████████
  weight 0.71   loss   0.0675  ███████████████████
  weight 0.72   loss   0.0435  ████████████
  weight 0.73   loss   0.0255  ███████
  weight 0.74   loss   0.0135  ████
  weight 0.75   loss   0.0075  ██   <- the lowest
  weight 0.76   loss   0.0075  ██
  weight 0.77   loss   0.0135  ████
  weight 0.78   loss   0.0255  ███████
  weight 0.79   loss   0.0435  ████████████
  weight 0.8    loss   0.0675  ███████████████████
```

We have zoomed in on the bottom of the valley (the bars are long again because they adapt to the range). Now the best is
between 0.75 and 0.76, which have the same loss: the bottom is right in the middle.
</details>

**Step 3.** Closer still: between 0.75 and 0.76, in steps of 0.001.

```
python3 en/lessons/03-valley/lesson.py --from 0.75 --to 0.76 --step 0.001
```

<details><summary>What you should see</summary>

<!-- expected -->
```
  weight 0.75   loss   0.0075  ████████████████████████████
  weight 0.751  loss   0.0072  ███████████████████████████
  weight 0.752  loss   0.0070  ██████████████████████████
  weight 0.753  loss   0.0069  ██████████████████████████
  weight 0.754  loss   0.0068  █████████████████████████
  weight 0.755  loss   0.0067  █████████████████████████   <- the lowest
  weight 0.756  loss   0.0068  █████████████████████████
  weight 0.757  loss   0.0069  ██████████████████████████
  weight 0.758  loss   0.0070  ██████████████████████████
  weight 0.759  loss   0.0072  ███████████████████████████
  weight 0.76   loss   0.0075  ████████████████████████████
```

There it is: **0.755**, with a loss of about 0.00675 (the programs print four digits of it: sometimes you will read 0.0067,
sometimes 0.0068, but it is the same bottom). The average step of whoever took those walks is 75 and a half centimetres.
Nobody typed that in: it came out of the examples.
</details>

We found the right weight by trying them. So why not always do that? To understand, let's add **just one weight**, and count the
attempts.

What would a second weight be for? So far the model looked at one thing only: how many steps you took. But uphill, steps are
shorter. A more careful model could count the steps on the flat and the ones uphill separately, with a knob for each:

```
kilometres = weight1 × steps on the flat + weight2 × steps uphill
```

We won't build it now (two knobs together come in lesson 07). Here we care about one question only: **how many attempts** does it
take to find both?

Think of the lock on a suitcase, the kind with little wheels. With a single wheel you try its positions and you are done. With two
wheels it is not enough to try first one and then the other: it opens only with the right **pair**. So, for **every** position of the
first, you have to try **all** those of the second. Our knobs are the same: the best weight for the flat depends on the one you have
set for uphill.

**Step 4.** Two weights, with 16 values to try for each, as in step 1.

```
python3 en/lessons/03-valley/lesson.py --how-many 2
```

<details><summary>What you should see</summary>

<!-- expected -->
```
16 values to try for each of 2 weights
attempts needed: 16 x 16 = 256
```

Not 16 + 16, but **16 × 16**: sixteen values of the second weight for each of the sixteen of the first. From 16 attempts we have gone
to 256, by adding a single knob.
</details>

**Step 5.** One more knob: three weights. Before you press, try to say what will come out.

```
python3 en/lessons/03-valley/lesson.py --how-many 3
```

<details><summary>What you should see</summary>

<!-- expected -->
```
16 values to try for each of 3 weights
attempts needed: 16 x 16 x 16 = 4096
```

Times 16 again: more than four thousand. That is the rule: **every extra weight multiplies the attempts by 16**.
</details>

**Step 6.** Now ten weights. That is still very few.

```
python3 en/lessons/03-valley/lesson.py --how-many 10
```

<details><summary>What you should see</summary>

<!-- expected -->
```
16 values to try for each of 10 weights
attempts needed: 1099511627776
```

More than a million million attempts. And the models that write have millions or billions of weights: trying every combination is
impossible for any computer. We need a way to go down into the valley **without looking at all of it**. That is the next lesson, and to
learn it we go back to our single weight.
</details>

## What you have seen

- The loss, seen for all the weights, has the shape of a valley with a bottom.
- The bottom is the best weight: 0.755.
- Every extra weight **multiplies** the attempts by 16: trying them all works only when there are very few weights.

## The new words

- **Minimum**: the bottom of the valley, the point where the loss is lowest.
- **Exhaustive search** (or "brute force"): trying every possibility. It is what we did here, and it is what can't be done
  with many weights.

## Done when…

You have found 0.755 by narrowing the range, and you can say why with two weights the attempts are 16 × 16 and not 16 + 16.

← [Lesson 02](../02-loss/README.md) · → [Lesson 04 · The slope](../04-slope/README.md)
