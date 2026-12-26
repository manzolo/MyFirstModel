# Lesson 06 · The length of the move

Chapter **Clay** · [🎬 video](../../../video/06-learning-rate.mp4) · [the code](lesson.py)

## Where we are

In lesson 05 the weight reached the bottom of the valley by itself. Each move used "a small piece" of the slope, and that piece was
fixed: 0.01. I had chosen it. Now you choose it, and we see what happens when it is wrong.

## The idea

That number is called the **learning rate** (`lr` for short). The move is the same as before:
`new weight = old weight − learning rate × slope`. The minus decides the **direction**, the learning rate the **length**: for the same
slope, the bigger it is, the longer the move.

- **Too small**: ant steps. It goes down, but it takes thousands of moves.
- **Right**: a few moves and you are at the bottom.
- **Too big**: the move is so long that **you jump to the other side of the valley**, and land higher than where you
  started. From there the slope is even steeper, and the next jump even longer. Instead of going down, you go up.

It is usually chosen by trying, and the good value **changes from one problem to another**: it depends on the data and on the
model. Here 0.04 blows up; in the next lessons, with other data, we will use 0.05 and even 1. It is the first knob anyone who
trains a model learns to turn, and it is why a training run sometimes "doesn't start" or "blows up".

## The code

The only thing that changes from lesson 05: the small piece is no longer fixed, it comes from outside.

```python
def train(weight, moves, lr):
    history = [(0, weight, loss(weight))]
    for move in range(1, moves + 1):
        weight = weight - lr * slope(weight)
        history.append((move, weight, loss(weight)))
    return history
```

## Let's try

**Step 1.** The value we had before, 0.01, to have something to compare with.

```
python3 en/lessons/06-learning-rate/lesson.py --lr 0.01 --moves 20
```

<details><summary>What you should see</summary>

<!-- expected head=7 tail=2 -->
```
  move    0  weight =       0.0000   loss =        17.1075  ██████████████
  move    1  weight =       0.4530   loss =         2.7429  ███
  move    2  weight =       0.6342   loss =         0.4445
  move    3  weight =       0.7067   loss =         0.0768
  move    4  weight =       0.7357   loss =         0.0180
  move    5  weight =       0.7473   loss =         0.0085
  move    6  weight =       0.7519   loss =         0.0070
  ...
  move   20  weight =       0.7550   loss =         0.0068
  reached the bottom
```

As in lesson 05: in about ten moves it is at the bottom.
</details>

**Step 2.** Ten times smaller: 0.001.

```
python3 en/lessons/06-learning-rate/lesson.py --lr 0.001 --moves 20
```

<details><summary>What you should see</summary>

<!-- expected head=5 tail=3 -->
```
  move    0  weight =       0.0000   loss =        17.1075  ██████████████
  move    1  weight =       0.0453   loss =        15.1170  ██████████████
  move    2  weight =       0.0879   loss =        13.3581  █████████████
  move    3  weight =       0.1279   loss =        11.8040  ████████████
  move    4  weight =       0.1655   loss =        10.4308  ██████████
  ...
  move   19  weight =       0.5220   loss =         1.6356  ██
  move   20  weight =       0.5360   loss =         1.4460  █
  the loss is going down but is not at the bottom yet (0.0068)
```

It goes down, but in tiny steps: after 20 moves it is only at 0.54 and the loss is still 1.4. It would get there: change
`--moves` to 2000 and see.
</details>

**Step 3.** Make a bet before you press: with 0.04, four times bigger than the good value, will it be faster?

```
python3 en/lessons/06-learning-rate/lesson.py --lr 0.04 --moves 8
```

<details><summary>What you should see</summary>

<!-- expected -->
```
  move    0  weight =       0.0000   loss =        17.1075  ██████████████
  move    1  weight =       1.8120   loss =        33.5242  ██████████████
  move    2  weight =      -0.7248   loss =        65.7010  ██████████████
  move    3  weight =       2.8267   loss =       128.7675  ██████████████
  move    4  weight =      -2.1454   loss =       252.3777  ██████████████
  move    5  weight =       4.8156   loss =       494.6539  ██████████████
  move    6  weight =      -4.9298   loss =       969.5152  ██████████████
  move    7  weight =       8.7137   loss =      1900.2433  ██████████████
  move    8  weight =     -10.3872   loss =      3724.4703  ██████████████
  the loss went up: the moves are too long
```

**It blows up.** Look at the weight: 1.8, then −0.7, then 2.8, then −2.1. It jumps from one side to the other, further away
each time. The loss doubles at every move. A learning rate that is too high is not "faster": it simply does not work.

(If you try 2000 moves, at some point the weight gets stuck on an absurd number with fourteen digits. It has not recovered: it
is so big that moving it "by a hair" no longer changes anything, and the slope can't be measured.)
</details>

**Step 4.** Look for the border: 0.03.

```
python3 en/lessons/06-learning-rate/lesson.py --lr 0.03 --moves 12
```

<details><summary>What you should see</summary>

<!-- expected -->
```
  move    0  weight =       0.0000   loss =        17.1075  ██████████████
  move    1  weight =       1.3590   loss =        10.9512  ███████████
  move    2  weight =       0.2718   loss =         7.0112  ███████
  move    3  weight =       1.1416   loss =         4.4896  ████
  move    4  weight =       0.4458   loss =         2.8758  ███
  move    5  weight =       1.0024   loss =         1.8429  ██
  move    6  weight =       0.5571   loss =         1.1819  █
  move    7  weight =       0.9133   loss =         0.7588  █
  move    8  weight =       0.6283   loss =         0.4881
  move    9  weight =       0.8563   loss =         0.3148
  move   10  weight =       0.6739   loss =         0.2039
  move   11  weight =       0.8199   loss =         0.1329
  move   12  weight =       0.7031   loss =         0.0875
  the loss is going down but is not at the bottom yet (0.0068)
```

It bounces here too (1.36, then 0.27, then 1.14…), but each bounce is a little lower than the one before: it gets there, wasting
a lot of road. Between 0.03 and 0.04 lies the border between "arrives" and "blows up".
</details>

## What you have seen

- The same training can be slow, right, or blow up: it depends only on the length of the move.
- A higher learning rate does not mean learning faster.
- The right value is found by trying.

## The new words

- **Learning rate** (`lr`): the number the slope is multiplied by to get the move.
- **To diverge**: when the loss goes up instead of down. It is the sign of a learning rate that is too high.
- **To converge**: when the loss goes down and settles. It is what we want.

## Done when…

You can make the weight reach 0.755 in three ways (slowly, just right, bouncing) and you can say why it blows up with 0.04.

## End of the Clay chapter

You have built, piece by piece, a model that learns: a rule with a weight, a mark, a slope, a move repeated over and over.
**Everything that comes next is this**, with more weights put together in a clever way. In the next chapter, **Brick**, the
weights become two, then three: the neuron is born.

← [Lesson 05](../05-training/README.md) · → [Lesson 07 · Two knobs](../07-bias/README.md)
