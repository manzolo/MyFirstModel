# My first model

[Versione italiana](../README.md)

**[Open the lessons in the page](https://manzolo.github.io/MyFirstModel/#en/README.md)**: nothing to install.

**Together we build, from scratch, a small artificial intelligence model. And while we build it, we understand what
weights, loss, gradient, neurons and all those words you keep hearing really are.**

With clay, water and sun you make a brick. With many bricks a wall, then a house, then a palace. Here we start from the
clay: one single number. The goal is a model that writes, with its weights published and the recipe to make it again.

**You don't need to know anything beforehand**: no maths, no programming, not even what a model is. Every word is
explained at the moment it is needed, and every idea is tried out straight away. Lessons 00 to 14 don't ask
you to install anything: you do them **inside the page**, with a real Python running in the browser. Only the five PyTorch ones, at the
end, have to be run on your own PC; but those too can be followed by reading, or by watching the videos.

## Before you trust it

**This project was made for learning, first of all by its author**, who started from zero and builds it while studying,
with the help of an AI (Claude, by Anthropic). It is not written by an expert and **it may contain mistakes**: in the
explanations, in the code, in the translation. The programs are tested, but tests only catch what somebody thought of
checking. If something doesn't add up, you may well be right: check it elsewhere too, and report it if you can.

## Start here

→ [Lesson 00 · What we are about to build](lessons/00-rule-by-hand/README.md)

## Three ways, the same path

- **In the page**: every step has its own "Run" button and a field with the values to change. You can do everything with the
  keyboard (Tab, Enter) or with a few taps.
- **Watching**: every lesson has its video, with the same numbered steps as the page, a button to jump to each step, subtitles
  and a transcript. The voice is Italian and the video shows the Italian page; subtitles and transcript are in English.
- **In the terminal**: the same commands, on the same files. All you need is Python 3.

The page has no copy of the lessons of its own: it shows these very files and runs these very `lesson.py`. What the page
prints is what the terminal prints.

## What a lesson looks like

Always the same: **where we are** · **the idea**, with an image · **the code**, a few lines explained (you can skip it) ·
**let's try**, in numbered steps, each with its "what you should see" box to open *after* trying · **what you have seen** ·
**the new words** · **done when…**

One lesson, one idea. Every lesson starts from what came before and adds one piece.

## The path

| | Chapter | Lessons |
|---|---|---|
| ✅ | **Before we start** | [00 what we are about to build](lessons/00-rule-by-hand/README.md) |
| ✅ | **Clay**: a number that learns | [01 a rule with a hole in it](lessons/01-one-weight/README.md) · [02 how wrong is it?](lessons/02-loss/README.md) · [03 the valley](lessons/03-valley/README.md) · [04 the slope](lessons/04-slope/README.md) · [05 training](lessons/05-training/README.md) · [06 the length of the move](lessons/06-learning-rate/README.md) |
| ✅ | **Brick**: the neuron | [07 two knobs](lessons/07-bias/README.md) · [08 the neuron](lessons/08-neuron/README.md) · [09 yes or no](lessons/09-activation/README.md) |
| ✅ | **Wall**: the network | [10 one neuron is not enough](lessons/10-layers/README.md) · [11 the network learns by itself](lessons/11-learning-layers/README.md) · [12 the blame goes backwards](lessons/12-blame/README.md) · [13 backpropagation](lessons/13-backprop/README.md) · [14 put the pieces back together](lessons/14-workbench/README.md) |
| ✅ | **At home, with PyTorch**: on your own computer | [1 the workshop](pytorch/01-setup/README.md) · [2 the same network](pytorch/02-same-network/README.md) · [3 the digits and the exam](pytorch/03-digits/README.md) · [4 the weights file](pytorch/04-weights-file/README.md) · [5 a model that writes](pytorch/05-writer/README.md) |
| ⏳ | **House**: real data | handwritten digits · finding out whether it really learned · the weights file |
| ⏳ | **Palace**: a model that writes | from text to numbers · guessing the next letter · embedding · attention · our little GPT |
| ⏳ | **Delivery** | training it on a real text · letting it write · publishing the weights |

Lessons 00–14 are plain Python, with the sums written out by hand: that is why they run in the page too, and so will the chapters
in preparation (⏳). The PyTorch chapter is done on your own computer instead, from the terminal: in the page you read it and watch
it. You can do it right after the Wall. The words met so far are in the [glossary](glossary.md).

## From the terminal

```
git clone https://github.com/manzolo/MyFirstModel.git
cd MyFirstModel
python3 en/lessons/00-rule-by-hand/lesson.py
```

To have the page on your own computer, from the repo folder: `python3 tools/serve.py 8000` (or `make serve`), then open
`http://localhost:8000/#en/README.md`.

## For those who want to check

```
make test
```

Every lesson has its expected results, worked out by hand, and every "what you should see" box is compared with what the command
really prints. (The programs of the PyTorch chapter have their own tests: `make test-pytorch`.) Then the tests themselves are put to
the test: one line at a time is broken on purpose in a copy of the lessons, to see whether they notice. `make check-page` opens the page
in a Chrome without a window, presses "Run" on every step and compares with the terminal.

The English programs and pictures are generated from the Italian ones by `make english`: the code is the same, only the sentences
change.

## Licences

Everything is open, **except the voice of the videos**.

- **Code**: MIT.
- **Lesson texts, pictures, video scripts and subtitles**: CC BY-SA 4.0.
- **Data**: only public domain or freely licensed, stated in the lesson that uses them (*Pinocchio* is in the public domain, the
  digits are CC BY 4.0).
- **Voice of the videos**: it is synthetic, made with XTTS-v2, whose licence (Coqui Public Model License) allows **non-commercial
  use only**. So the videos, as they are, cannot be used commercially. Anyone who needs to can make the voice again with another
  program: scripts and subtitles are here.

See [`LICENSE`](../LICENSE).
