# At home, with PyTorch 5 · A model that writes

Chapter **At home, with PyTorch** · [🎬 video](../../../video/pytorch-05-writer.mp4) · [the code](lesson.py)

## Where we are

You have everything you need: a network, the training, the exam, the weights file. With these pieces we build the thing we set out for: a model that **writes**.

## The idea

Writing seems a world away from recognising digits. Yet it is the same job, with a single question:

```
given the last 16 letters, which one comes next?
```

If the network can answer, it can write: it guesses a letter, adds it to the text, and we ask again. One at a time.

And the examples with the right answer? They are **free**: every stretch of a book is full of them. In a story, after "once upon a tim" comes "e": the book says so. We will use *Pinocchio*, in the **original Italian**: 238
thousand letters, so more than two hundred thousand examples. You don't need to read Italian: neither does the model.

Let's follow the journey of a single example, from start to finish. The model has 16 signs in front of it, spaces included: `l povero buratti` (the end of "the poor puppe…"). It has to say which one comes next.

**1. From letters to numbers.** The network can only calculate with numbers. So there is a table, with a row of 24 numbers for each letter: every time a "b" appears, we take the row of the "b". At the start those numbers are random, and
the training corrects them like all the other weights. The table is called an **embedding**. The 16 rows, one after the other, make 16 × 24 = 384 numbers: they are the inputs of the network.

**2. Inside the network.** There is a layer of 512 neurons, like the ones you know: weighted sum, plus bias. Only the activation changes: instead of the sigmoid there is the **ReLU**, the simplest there is. If the sum is negative it answers
0, if it is positive it leaves it as it is.

**3. From numbers to a letter.** At the end there are 69 neurons, one for each sign that appears in the book (letters, capitals, spaces, punctuation). As with the digits: each gives its score. Then the 69 scores become **probabilities**, which
all together make 100%. This step is called **softmax**.

**4. The mark.** The book says that next came "n". The loss looks at one thing only: how much probability the model had given to that "n". A lot, low loss. A little, high loss. It is called **cross-entropy**.

**5. The correction.** It is the usual circle: the blame travels back, all the way to the numbers in the table, and all the weights shift a little. With two adjustments to go faster: at each move we look at 512 examples picked at random, not
at all of them; and the move is made by **Adam**, an optimizer that also takes the previous moves into account and adjusts the length of the step by itself for each weight.

## Let's try

**Step 1.** Off to school. The last tenth of the book is kept aside for the exam.

```
.venv/bin/python en/pytorch/05-writer/lesson.py --train
```

<details><summary>What you should see</summary>

<!-- expected -->
```
238363 letters, 69 different; 234173 weights; running on the graphics card
the exam: the pages it never studies
  move      0   loss = 4.287   guessed  0.9 out of 100
  move    400   loss = 1.951   guessed 40.5 out of 100
  move    800   loss = 1.808   guessed 44.7 out of 100
  move   1200   loss = 1.759   guessed 46.2 out of 100
  move   1600   loss = 1.744   guessed 46.7 out of 100
  move   2000   loss = 1.745   guessed 47.3 out of 100
  move   2400   loss = 1.752   guessed 48.1 out of 100
  4 seconds; weights saved in en/pytorch/out/writer.pt, 0.9 MB
```

At the start it guesses one in a hundred, at the end almost one in two, on pages it has never seen. It takes a few seconds with the graphics card, and a little longer with the processor alone. Your numbers may differ slightly.

Try `--moves 6000` too: at some point the loss on the unseen text stops going down and **goes back up**. It is the overfitting of the digits lesson: it has started to learn the book by heart.
</details>

**Step 2.** Let's ask it the question, just once. "Il povero buratti…" is the beginning of "the poor puppet": in Italian, puppet is *burattino*.

```
.venv/bin/python en/pytorch/05-writer/lesson.py --next "il povero buratti"
```

<details><summary>What you should see</summary>

<!-- expected -->
```
after “il povero buratti” the model expects:
  n        97.2%  ███████████████████████████████████████
  space     1.1%
  a         0.3%
  z         0.3%
  ,         0.2%
```

It is almost certain: "n". It has read *burattino* many times.
</details>

**Step 3.** Now let it write, letter after letter.

```
.venv/bin/python en/pytorch/05-writer/lesson.py --write 300
```

<details><summary>What you should see</summary>

<!-- expected -->
```
Pinocchio piangendo di correre di trottamando a colla bezza di
legno stello che la tempuna di polli che ampautto le la strada chi
il suo babbo da pantiare! I fugli detti allarsi mentisi dol
tornato e scaretto, per dei capella il via tutto Pincuoco fu
condutto il braccipo promette per la volte e che cosa se no
```

It means nothing, not even to an Italian. And yet look closely: the words have the right length, there are the spaces, the commas, the dashes of the dialogues, and many of the words really are Italian. Nobody taught it what a word is.
</details>

**Step 4.** When it writes, the model does not always take the most likely letter: it **draws lots**, and the likely ones come up more often. The **temperature** is the knob of this draw. Low, the favourites almost always win. High, the others have
a better chance too. The weights don't change.

```
.venv/bin/python en/pytorch/05-writer/lesson.py --write 300 --temperature 1.5
```

<details><summary>What you should see</summary>

<!-- expected -->
```
Pinocchio pirreva illenzo, quatto ciccarmi, no trovò due moncanti,
era blleando. — trovutiva che saccino; medcatellarra.».
— Piscendatosto questa pel inand'orlavriantezio. — ssi monti? —
Rrgòzzontrotospedi?
— Èplò — Pinoccherai voss'uo cold'ocgi ensvagnia. Vuorirate gli
reccato, che mandar tutto, voldando i d
```

Too daring: it turns into a mess. Try 0.3 too, which is cautious and repetitive.
</details>

## What it lacks

It sees 16 letters and that's it: by the end of a sentence it has already forgotten how it began. And it has read only one book. Models like ChatGPT or Claude do **the same job**, guessing the next piece, with three differences:

- they look back over many pages, and choose by themselves which words to pay attention to (the mechanism is called **attention**);
- they work with pieces of words (**tokens**) instead of letters;
- they have billions of weights and have read an immense library; then they are trained further, to answer questions.

We will build attention by hand, in the Palace chapter.

## What you have seen

- For a model, writing is guessing the next piece, many times over.
- Any text is full of ready-made examples.
- Your model has 234 thousand weights, in a file of 0.9 megabytes (the list of the letters is in there too: without it the numbers would mean nothing). You made it yourself, at home.

## The new words

- **Embedding**: the numbers that represent a letter (or a word). They are learned, like the weights.
- **ReLU**: an activation: zero if the sum is negative, otherwise the sum itself.
- **Softmax**: turns scores into probabilities.
- **Cross-entropy**: the loss for choosing among many answers.
- **Context** (*context window*): how much text the model sees before answering.
- **Temperature**: how much risk the model takes when choosing.
- **Language model**: a model that guesses how a text goes on.

## Done when…

You have read a few lines written by your model, and you can say why they look like Italian but make no sense.

*Le avventure di Pinocchio* by Carlo Collodi (1826–1890) is in the public domain. The text comes from the Project Gutenberg transcription (no. 52484), reduced to the story alone.

← [4 · The weights file](../04-weights-file/README.md) · → [Back to the path](../../README.md)
