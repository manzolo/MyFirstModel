# Lesson 02 · How wrong is it? A mark for the weight

Chapter **Clay** · [🎬 video](../../../video/02-loss.mp4) · [the code](lesson.py)

## Where we are

In lesson 01 you looked for the right weight by eye, comparing bars. That works while the weights are far apart; when
they get close you can no longer tell which one is better. Above all, a computer has no eyes. To make it do the work we
need **one single number** that says how wrong the model is.

## The idea

We build that number in three moves.

**One: the mistake on each walk.** What the model says, minus the truth. If the model says 1.0 km and the walk was 1.5,
the mistake is −0.5.

**Two: we square it**, that is, we multiply it by itself. −0.5 × −0.5 makes 0.25. Why? For two reasons:

- a square is never negative. If we added the mistakes as they are, a mistake of −0.5 and one of +0.5 would make zero, and
  a model that is always wrong would look perfect;
- one big mistake weighs much more than many small ones: being off by 2 costs 4, being off by 0.5 costs 0.25.

**Three: we take the average** of the four squares, so the number does not depend on how many walks we have.

That final number is called the **loss**. It is the weight's mark, but the other way round from school: **the lower, the
better**. Zero would mean no mistakes at all.

## The code

To the file of lesson 01 we add this:

```python
def loss(weight, data=WALKS):
    total = 0.0
    for steps, km in data:
        mistake = predict(weight, steps) - km
        total += mistake * mistake
    return total / len(data)
```

For each walk: work out the mistake, multiply it by itself and add it to the total. At the end, divide by the number of
walks. They are the three moves above, one per line.

## Let's try

**Step 1.** The mark of weight 0.5, with the sum worked out step by step.

```
python3 en/lessons/02-loss/lesson.py --weight 0.5
```

<details><summary>What you should see</summary>

<!-- expected -->
```
weight = 0.5
     thousands   true     model   mistake       squared
             2   1.50      1.00     -0.50        0.2500
             4   3.10      2.00     -1.10        1.2100
             6   4.40      3.00     -1.40        1.9600
             8   6.10      4.00     -2.10        4.4100
                            sum of the squares        7.8300
                       divided by 4 = the loss        1.9575
```

Read the table from the left: how long the walk really was, what the model said, the mistake, the mistake squared. Below,
the sum of the four squares and their average: **1.9575**. This is the loss of weight 0.5.
</details>

**Step 2.** Now weight 0.8. Before you press, make a bet: will the loss be higher or lower than 1.9575?

```
python3 en/lessons/02-loss/lesson.py --weight 0.8
```

<details><summary>What you should see</summary>

<!-- expected -->
```
weight = 0.8
     thousands   true     model   mistake       squared
             2   1.50      1.60     +0.10        0.0100
             4   3.10      3.20     +0.10        0.0100
             6   4.40      4.80     +0.40        0.1600
             8   6.10      6.40     +0.30        0.0900
                            sum of the squares        0.2700
                       divided by 4 = the loss        0.0675
```

**0.0675**: almost thirty times lower. Now "0.8 is better than 0.5" is no longer an impression: it is two numbers you can
compare.
</details>

**Step 3.** Now you can settle what you couldn't settle by eye: which is better, 0.7 or 0.8?

```
python3 en/lessons/02-loss/lesson.py --weight 0.7
```

<details><summary>What you should see</summary>

<!-- expected -->
```
weight = 0.7
     thousands   true     model   mistake       squared
             2   1.50      1.40     -0.10        0.0100
             4   3.10      2.80     -0.30        0.0900
             6   4.40      4.20     -0.20        0.0400
             8   6.10      5.60     -0.50        0.2500
                            sum of the squares        0.3900
                       divided by 4 = the loss        0.0975
```

0.0975 against 0.0675: 0.8 wins, by a little. The best weight of all is somewhere in between.
</details>

**Step 4.** Now you look for the weight with the lowest loss you can find.

```
python3 en/lessons/02-loss/lesson.py --weight 0.75
```

<details><summary>What you should see</summary>

<!-- expected -->
```
weight = 0.75
     thousands   true     model   mistake       squared
             2   1.50      1.50     +0.00        0.0000
             4   3.10      3.00     -0.10        0.0100
             6   4.40      4.50     +0.10        0.0100
             8   6.10      6.00     -0.10        0.0100
                            sum of the squares        0.0300
                       divided by 4 = the loss        0.0075
```

Around 0.75 the loss drops below 0.01. But it never reaches zero, whatever weight you try: the four walks are not perfect,
and no rule of the kind "weight × steps" can reproduce them all. That is fine: we are looking for the weight that is
**least** wrong, not one that is never wrong.
</details>

## What you have seen

- "How wrong the model is" can be summed up in a single number.
- With that number, two weights can be compared without looking at anything: the one with the lower loss wins.
- With these four walks and a single weight, the loss cannot reach zero.

## The new words

- **Loss**: the number that says how wrong the model is on the examples. When people train a model, this is what they watch
  going down on the screen.
- **Mean squared error**: the recipe we used (mistake, square, average). There are others; later on we will meet one that
  suits text.

## Done when…

You have found a weight with a loss below 0.01, and you can say why it cannot reach zero.

← [Lesson 01](../01-one-weight/README.md) · → [Lesson 03 · The valley](../03-valley/README.md)
