# Lesson 08 · The neuron

Chapter **Brick** · [🎬 video](../../../video/08-neuron.mp4) · [the code](lesson.py)

## Where we are

The model of lesson 07 looked at one thing only (the pizzas) and had one weight and one bias. But an answer hardly ever
depends on one thing. In this lesson the model looks at **several things together**, and by doing so it becomes the piece
everything else is built from: the neuron.

## The idea

The pizzeria sells drinks too. The receipts now have two quantities:

| pizzas | drinks | paid |
|---|---|---|
| 1 | 0 | €10.00 |
| 2 | 1 | €19.50 |
| 1 | 2 | €15.00 |
| 3 | 2 | €29.00 |

(there are seven of them in the file). The rule gets one piece longer:

```
paid = weight1 × pizzas + weight2 × drinks + bias
```

**Every input has its own weight.** Multiply each input by its weight, add everything up, add the bias. This operation is
called a **weighted sum**, and the thing that does it is a **neuron**.

![A neuron: each input is multiplied by its weight, everything is added up, the bias is added and one number comes out.](neuron.svg)

The name comes from brain cells, but don't be impressed: it is some multiplications and a sum. With two inputs or with a
thousand, a neuron does this and nothing else.

And how do we train it? As in lesson 07: one slope per weight (moving them one at a time), one for the bias, and at each move
we correct them all.

## The code

```python
def neuron(weights, bias, inputs):
    total = bias
    for w, x in zip(weights, inputs):
        total += w * x
    return total
```

`weights` is the list of the weights, `inputs` the list of the inputs. Start from the bias; then take each weight with its
input (`zip` pairs them up: first with first, second with second), multiply them and add them to the total. The same function
works for two inputs or for two thousand.

## Let's try

**Step 1.** Let the neuron learn from the receipts.

```
python3 en/lessons/08-neuron/lesson.py --moves 500
```

<details><summary>What you should see</summary>

<!-- expected -->
```
  move     0   w = [ 0.000,  0.000]   b =  0.000   loss =  501.1071
  move   100   w = [ 7.041,  2.541]   b =  2.821   loss =    0.0049
  move   200   w = [ 7.010,  2.510]   b =  2.956   loss =    0.0003
  move   300   w = [ 7.003,  2.503]   b =  2.989   loss =    0.0000
  move   400   w = [ 7.001,  2.501]   b =  2.997   loss =    0.0000
  move   500   w = [ 7.000,  2.500]   b =  2.999   loss =    0.0000

  for the model: pizza 7.00 euros, drink 2.50 euros, delivery 3.00 euros
```

Three numbers to find, and it finds them all: **pizza 7 euros, drink 2.50, delivery 3**. It worked out by itself how much each
thing counts in the final bill, looking at receipts where pizzas and drinks are mixed together.
</details>

**Step 2.** Now the test that matters: an order it **has never seen**. Six pizzas and three drinks are not on any receipt. (The
command starts from scratch: it trains the neuron again and then asks it the question.)

```
python3 en/lessons/08-neuron/lesson.py --moves 500 --pizzas 6 --drinks 3
```

<details><summary>What you should see</summary>

<!-- expected -->
```
  move     0   w = [ 0.000,  0.000]   b =  0.000   loss =  501.1071
  move   100   w = [ 7.041,  2.541]   b =  2.821   loss =    0.0049
  move   200   w = [ 7.010,  2.510]   b =  2.956   loss =    0.0003
  move   300   w = [ 7.003,  2.503]   b =  2.989   loss =    0.0000
  move   400   w = [ 7.001,  2.501]   b =  2.997   loss =    0.0000
  move   500   w = [ 7.000,  2.500]   b =  2.999   loss =    0.0000

  for the model: pizza 7.00 euros, drink 2.50 euros, delivery 3.00 euros
  an order never seen, 6 pizzas and 3 drinks: the model says 52.50
```

52.50 euros: 6 × 7 + 3 × 2.50 + 3. Correct, without ever having seen it. This is why people build models: not to repeat the
examples, but to answer well **on new cases**.
</details>

**Step 3.** With few moves the price list is still wrong. Try 30, on the same order.

```
python3 en/lessons/08-neuron/lesson.py --moves 30 --pizzas 6 --drinks 3
```

<details><summary>What you should see</summary>

<!-- expected -->
```
  move     0   w = [ 0.000,  0.000]   b =  0.000   loss =  501.1071
  move     6   w = [ 6.497,  3.309]   b =  2.339   loss =    1.6648
  move    12   w = [ 6.950,  2.832]   b =  2.392   loss =    0.1924
  move    18   w = [ 7.074,  2.685]   b =  2.441   loss =    0.0594
  move    24   w = [ 7.103,  2.636]   b =  2.486   loss =    0.0415
  move    30   w = [ 7.105,  2.615]   b =  2.527   loss =    0.0344

  for the model: pizza 7.11 euros, drink 2.61 euros, delivery 2.53 euros
  an order never seen, 6 pizzas and 3 drinks: the model says 53.00
```

After 30 moves the prices are not the real ones yet, and the bill for the new order is wrong too. A model that is trained too
little gets the examples wrong **and** the new cases too.
</details>

## What you have seen

- A neuron: many inputs, one weight each, a sum, a bias.
- It is trained like everything else: one slope per parameter.
- Here the model answers well on a new order too. That does not happen automatically: to know it, you have to **try it on examples
  kept aside**, never used to correct the weights. We will come back to this with real data.

## The new words

- **Neuron**: the brick of neural networks. It makes the weighted sum of its inputs and adds the bias.
- **Weighted sum**: each input times its weight, all added up.
- **To generalise**: to answer well on new cases, not in the examples. It is the point of it all.

## Done when…

You have had the neuron work out the bill of an order of your choice, and checked by hand that it is right.

← [Lesson 07](../07-bias/README.md) · → [Lesson 09 · Yes or no](../09-activation/README.md)
