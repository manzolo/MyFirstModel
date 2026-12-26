# Lesson 14 · Put the pieces back together

Chapter **Wall** · [🎬 video](../../../video/14-workbench.mp4) · [the code](lesson.py)

## Where we are

You have watched a model that learns being built, one piece at a time. But watching is not the same as assembling. This lesson teaches nothing new: it is a **workbench**. I give you a
training with four holes and you put in the right pieces. If you get one wrong, you see it straight away from how it behaves.

## The idea

Every training in this course, from the single weight to the network, is made of four pieces in a circle:

1. **the model** gives an answer;
2. **the loss** says how wrong it is;
3. **the slope** says which way to move each weight;
4. **the move** moves it a little.

And back to the first. The problem is the pizzeria's (lesson 07): from the receipts we have to find 7 euros per pizza and 3 for delivery. For each hole you have **three pieces** to choose
from, and only one is right.

## The code

You write your choice as four digits, one per hole. For example `1233` means: piece 1 for the model, piece 2 for the loss, piece 3 for the slope, piece 3 for the move. The program assembles
those pieces and **really** makes 300 training moves: it doesn't give you a mark, it shows you what happens.

```python
for _ in range(MOVES):
    slope_w = slope_of(loss(w + nudge, b), loss(w - nudge, b), nudge)
    slope_b = slope_of(loss(w, b + nudge), loss(w, b - nudge), nudge)
    w, b = move(w, slope_w), move(b, slope_b)
```

## Let's try

**Step 1.** Look at the pieces on the bench.

```
python3 en/lessons/14-workbench/lesson.py --show
```

<details><summary>What you should see</summary>

<!-- expected -->
```
hole 1: the model
   1)  w + x + b
   2)  w * x + b
   3)  w * x
hole 2: the loss
   1)  average of the squared mistakes
   2)  sum of the mistakes, signs included
   3)  the mistake on the first example only
hole 3: the slope
   1)  loss a hair to the right
   2)  (loss on the right + loss on the left) / 2 hairs
   3)  (loss on the right - loss on the left) / 2 hairs
hole 4: the move
   1)  weight - learning rate x slope
   2)  weight + learning rate x slope
   3)  weight - learning rate
```

Before going on, choose one per hole and write the four digits down somewhere.
</details>

**Step 2.** Assemble. Start from 1111: some pieces are right, others are not. Compare it with the four digits you wrote down, and correct one hole at a time until you read "it
works!". Before you press, try to say **what** you are correcting: the pizzeria's sum, the mark, the slope or the direction of the move. One right correction may not be enough to see
an improvement: as long as another piece is wrong, it can blow up all the same.

```
python3 en/lessons/14-workbench/lesson.py --choices 1111
```

<details><summary>A hint for each hole (not the solution)</summary>

- The model: think of the pizzeria's bill. Three pizzas cost three times one pizza, plus the delivery.
- The loss: a mistake of +2 and one of −2 must not cancel out, and every example counts.
- The slope: it is a **difference** between two losses, divided by how far you moved.
- The move: you go **against** the slope, and the step is longer where it is steeper.
</details>

**Step 3.** Now that it works, break it on purpose: change only the last digit to 2.

```
python3 en/lessons/14-workbench/lesson.py --choices 2132
```

<details><summary>What you should see</summary>

<!-- expected -->
```
  hole 1, the model: w * x + b
  hole 2, the loss: average of the squared mistakes
  hole 3, the slope: (loss on the right - loss on the left) / 2 hairs
  hole 4, the move: weight + learning rate x slope
the training blew up: the weights became enormous
```

One wrong sign, and the weight runs **uphill** instead of downhill. It is one of the most common mistakes when writing a training by hand, and now you can recognise it.
</details>

**Step 4.** A sneakier fault: a model without a bias.

```
python3 en/lessons/14-workbench/lesson.py --choices 3131
```

<details><summary>What you should see</summary>

<!-- expected -->
```
  hole 1, the model: w * x
  hole 2, the loss: average of the squared mistakes
  hole 3, the slope: (loss on the right - loss on the left) / 2 hairs
  hole 4, the move: weight - learning rate x slope
 pizzas     paid    the model says
      1    10.00              7.85
      2    17.00             15.69
      3    24.00             23.54
      5    38.00             39.23
it has not learned: off by up to 2.15 euros
```

This one doesn't blow up: it runs quietly and is off by a couple of euros. The training is right, it is the **model** that has no way to represent the delivery. Faults that don't catch the eye are
the hardest to find.
</details>

<details><summary>The solution of step 2</summary>

2131: `w * x + b`, the average of the squared mistakes, the difference between the two losses, weight minus learning rate times slope.
</details>

## What you have seen

- A training is a circle of four pieces: model, loss, slope, move.
- Each wrong piece leaves a different trace: it blows up, it stands still, or it learns badly.
- The same structure holds for a single weight and for a model with billions of parameters.

## The new words

None: here we use the ones you already have.

## Done when…

You have read "it works!" and you can say in words what each of the four pieces does.

## End of the Wall chapter

Stop for a moment and look at what you have in your hands. A **model** made of **neurons** in **layers**, with its **weights** started at random. A **loss** that says how wrong it is.
**Backpropagation**, which finds the **gradient**. **Gradient descent**, which corrects the weights, with its **learning rate**. They were words you used to hear, and now you have put them together
with your own hands.

A model that writes is made of these same pieces: many more of them, and arranged in a particular way.

← [Lesson 13](../13-backprop/README.md) · → [At home, with PyTorch 1 · The workshop](../../pytorch/01-setup/README.md)
