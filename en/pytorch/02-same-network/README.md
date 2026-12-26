# At home, with PyTorch 2 · The same network, ten lines

Chapter **At home, with PyTorch** · [🎬 video](../../../video/pytorch-02-same-network.mp4) · [the code](lesson.py)

## Where we are

The workshop is ready. Before building new things, let's rebuild an old one: the network of the staircase light (lesson 13). That way you can see that PyTorch **does no magic**: it does what we did.

## The idea

Do you remember the circle of four pieces? Model, loss, slope, move. Here it is in PyTorch:

```python
for _ in range(moves):
    optimizer.zero_grad()                            # clear
    loss = ((network(INPUTS) - TRUTH) ** 2).mean()   # model and loss
    loss.backward()                                  # slopes
    optimizer.step()                                 # move
```

- `zero_grad()` forgets the slopes of the previous move;
- `network(INPUTS)` computes the answers for all four examples in one go;
- `loss.backward()` is **our whole lesson 13** in one word: the blame goes back, layer by layer;
- `optimizer.step()` moves each weight against its slope, by an amount set by the learning rate.

And you describe the network by listing its layers:

```python
network = torch.nn.Sequential(
    torch.nn.Linear(2, 2), torch.nn.Sigmoid(),   # 2 inputs, 2 neurons
    torch.nn.Linear(2, 1), torch.nn.Sigmoid(),   # final neuron
)
```

`Linear` is the weighted sum plus the bias; `Sigmoid` is the activation.

## Let's try

**Step 1.** The check that matters. We give PyTorch the same nine weights as in lesson 13 and compare the slopes: on the left the ones from **our** code, on the right its own.

```
.venv/bin/python en/pytorch/02-same-network/lesson.py --check
```

<details><summary>What you should see</summary>

<!-- expected -->
```
 weight        by hand   with PyTorch
      1   -0.002074698   -0.002074698
      2   -0.000358081   -0.000358081
      3   -0.002268001   -0.002268001
      4   -0.003377302   -0.003377302
      5   -0.003850366   -0.003850366
      6   -0.006266068   -0.006266068
      7   -0.026010510   -0.026010510
      8   -0.018523229   -0.018523229
      9   -0.045467244   -0.045467244
  they are the same slopes
```

Equal down to the last printed digit. The backpropagation you built by hand is the real one.
</details>

**Step 2.** Let's train it: same start, same 3000 moves.

```
.venv/bin/python en/pytorch/02-same-network/lesson.py
```

<details><summary>What you should see</summary>

<!-- expected -->
```
same starting weights as lesson 13 (seed 1), 3000 moves
  switches       lamp        the network says
  0  0           0             0.02
  0  1           1             0.98
  1  0           1             0.97
  1  1           0             0.02
  loss = 0.0006
```

The same answers as in lesson 13, and the same loss.
</details>

**Step 3.** And with the unlucky start, seed 2?

```
.venv/bin/python en/pytorch/02-same-network/lesson.py --seed 2
```

<details><summary>What you should see</summary>

<!-- expected -->
```
same starting weights as lesson 13 (seed 2), 3000 moves
  switches       lamp        the network says
  0  0           0             0.02
  0  1           1             0.50
  1  0           1             0.98
  1  1           0             0.50
  loss = 0.1257
```

PyTorch gets stuck too, at the same point as in lesson 11. A better tool does not change the landscape: when a training doesn't work, the things to look at are always the same.
</details>

## What you have seen

- PyTorch computes the same slopes as our code.
- The circle is always the same: model, loss, slope, move.
- What used to be fifty lines is now ten.

## The new words

- **Autograd**: the part of PyTorch that computes the slopes by itself (`backward`).
- **Optimizer**: the piece that makes the move. Ours is called SGD; there are cleverer ones.
- **Tensor**: the name PyTorch gives to tables of numbers.

## Done when…

You can say which line of the circle does the work of lesson 13.

← [1 · The workshop](../01-setup/README.md) · → [3 · Handwritten digits](../03-digits/README.md)
