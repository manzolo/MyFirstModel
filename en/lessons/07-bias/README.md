# Lesson 07 · Two knobs: the weight and the bias

Chapter **Brick** · [🎬 video](../../../video/07-bias.mp4) · [the code](lesson.py)

## Where we are

In the Clay chapter the model had only one number to adjust. It worked because the problem was as simple as can be: zero
steps, zero kilometres. Now let's take a problem where **one knob is not enough**, and add a second one.

## The idea

A pizzeria delivers to your door. You have four receipts:

| pizzas | paid |
|---|---|
| 1 | €10 |
| 2 | €17 |
| 3 | €24 |
| 5 | €38 |

We want a model that, given the pizzas, says how much you pay. Let's try the rule of the last chapter,
`paid = weight × pizzas`. It doesn't add up: one pizza is 10 euros, but two pizzas are 17, not 20. There is something you pay
**anyway**, only once: the delivery.

So the rule needs **two** holes:

```
paid = weight × pizzas + bias
```

The **weight** is what each extra pizza costs. The **bias** is what you pay even with zero pizzas: the starting point. They are
two knobs, and the model has to find both.

How? **Exactly as before.** Each knob has its own slope: I move the weight by a hair keeping the bias still, and see how the
loss changes; then I move the bias by a hair keeping the weight still. At each move I correct both, each against its own slope.
The list of the two slopes is the **gradient**.

From here on I use the short names everybody uses: `x` is the input (the pizzas), `w` the weight, `b` the bias.

## The code

```python
def predict(w, b, x):
    return w * x + b

def slopes(w, b):
    slope_w = (loss(w + NUDGE, b) - loss(w - NUDGE, b)) / (2 * NUDGE)
    slope_b = (loss(w, b + NUDGE) - loss(w, b - NUDGE)) / (2 * NUDGE)
    return slope_w, slope_b
```

`predict` is the rule with two holes. `slopes` works out the two slopes: in the first line only `w` moves, in the second only
`b`. The training is the one of lesson 05, with two correction lines instead of one.

## Let's try

**Step 1.** First the old model, with a single knob: the bias stays at zero.

```
python3 en/lessons/07-bias/lesson.py --no-bias
```

<details><summary>What you should see</summary>

<!-- expected -->
```
  move     0   w =   0.000   b =   0.000   loss =  602.2500
  move    50   w =   7.846   b =   0.000   loss =    2.0192
  move   100   w =   7.846   b =   0.000   loss =    2.0192
  move   150   w =   7.846   b =   0.000   loss =    2.0192
  move   200   w =   7.846   b =   0.000   loss =    2.0192
  move   250   w =   7.846   b =   0.000   loss =    2.0192
  move   300   w =   7.846   b =   0.000   loss =    2.0192

 pizzas     paid    the model says
      1    10.00              7.85
      2    17.00             15.69
      3    24.00             23.54
      5    38.00             39.23

  for the model: a pizza costs 7.85 euros, the delivery 0.00 euros
```

The weight stops at 7.85 and the loss does not go below 2. Look at the table: for one pizza it says 7.85 instead of 10, for five
it says 39.23 instead of 38. It gets every receipt wrong, and more moves would not help: **with a single knob this problem can't
be solved**.
</details>

**Step 2.** Now with both knobs.

```
python3 en/lessons/07-bias/lesson.py --moves 300
```

<details><summary>What you should see</summary>

<!-- expected -->
```
  move     0   w =   0.000   b =   0.000   loss =  602.2500
  move    50   w =   7.092   b =   2.682   loss =    0.0227
  move   100   w =   7.032   b =   2.889   loss =    0.0028
  move   150   w =   7.011   b =   2.961   loss =    0.0003
  move   200   w =   7.004   b =   2.986   loss =    0.0000
  move   250   w =   7.001   b =   2.995   loss =    0.0000
  move   300   w =   7.000   b =   2.998   loss =    0.0000

 pizzas     paid    the model says
      1    10.00             10.00
      2    17.00             17.00
      3    24.00             24.00
      5    38.00             38.00

  for the model: a pizza costs 7.00 euros, the delivery 3.00 euros
```

Watch `w` and `b` move together, and the loss go down almost to zero (0.0000 means "smaller than what we print": the bias is
2.998, not exactly 3). Rounded, the model says: **7 euros per pizza, 3 euros for delivery**. Check it on the receipts:
7 + 3 = 10, 14 + 3 = 17. Nobody told it the price list: it worked it out from four receipts.
</details>

**Step 3.** With only a few moves the job is left half done. Try 20.

```
python3 en/lessons/07-bias/lesson.py --moves 20
```

<details><summary>What you should see</summary>

<!-- expected -->
```
  move     0   w =   0.000   b =   0.000   loss =  602.2500
  move     3   w =   7.247   b =   2.148   loss =    0.1632
  move     6   w =   7.231   b =   2.200   loss =    0.1439
  move     9   w =   7.217   b =   2.249   loss =    0.1269
  move    12   w =   7.203   b =   2.294   loss =    0.1119
  move    15   w =   7.191   b =   2.338   loss =    0.0986
  move    18   w =   7.179   b =   2.378   loss =    0.0870
  move    20   w =   7.172   b =   2.403   loss =    0.0800

 pizzas     paid    the model says
      1    10.00              9.58
      2    17.00             16.75
      3    24.00             23.92
      5    38.00             38.26

  for the model: a pizza costs 7.17 euros, the delivery 2.40 euros
```

The weight is already close to 7, but the bias is still behind: the two knobs do not learn at the same speed. That is normal. It
takes more moves for both to arrive.
</details>

## What you have seen

- Some problems can't be solved with one weight: you need a starting point, the bias.
- With two knobs the method does not change at all: one slope each, and they are corrected together.
- The model found the pizzeria's price list from the receipts alone.

## The new words

- **Bias**: the number the model adds at the end, whatever the input. It is a parameter like the weight: it is learned in the
  same way.
- **Gradient**: now you can see why it has a name of its own. It is the list of the slopes, one per parameter. Here there are
  two; in a big model there are billions.

## Done when…

You have seen that without a bias the loss stops at 2, and that with the bias the model finds 7 and 3.

← [Lesson 06](../06-learning-rate/README.md) · → [Lesson 08 · The neuron](../08-neuron/README.md)
