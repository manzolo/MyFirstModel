# Lezione 03 · L'addestramento: il peso si corregge da solo

Capitolo **Argilla** · 🎬 video: non ancora girato · file: [`lesson.py`](lesson.py)

## Perché ci serve

Abbiamo un modello (00), un numero che dice quanto sbaglia (01) e la direzione in cui migliorare (02). Manca
solo di farlo fare alla macchina, da sola, tante volte. Questo è **addestrare**.

## L'idea

Nella nebbia: senti la pendenza, fai un passo in discesa, risenti la pendenza, altro passo. Fine.

```
peso nuovo = peso vecchio − passo × pendenza
```

Il **meno** è perché si va contro la pendenza: se è negativa il peso cresce, se è positiva cala.
Il `passo` decide quanto è lungo ogni passo. E siccome vicino al fondo la pendenza diventa piccola, i passi
si accorciano da soli: il peso rallenta e si ferma dove deve.

## Lo scriviamo

```python
def train(w, lr, steps):
    history = [(0, w, loss(w))]
    for step in range(1, steps + 1):
        w = w - lr * slope(w)
        history.append((step, w, loss(w)))
    return history
```

La riga che conta è una: `w = w - lr * slope(w)`. `lr` è la lunghezza del passo; `history` serve solo a
ricordare la strada fatta, per stamparla.

## Lo proviamo

**Passo 1.** Parti dal peso 0, il più ignorante possibile, e lascialo fare.

```
python3 lessons/03-training/lesson.py
```

<details><summary>Atteso (le prime righe e l'ultima)</summary>

```
  step   0  w =     0.0000  loss =      17.1075
  step   1  w =     0.4530  loss =       2.7429
  step   2  w =     0.6342  loss =       0.4445
  step   3  w =     0.7067  loss =       0.0768
  step   4  w =     0.7357  loss =       0.0180
  step   5  w =     0.7473  loss =       0.0085
  ...
  step  20  w =     0.7550  loss =       0.0068
```

Ha trovato 0,755 da solo: lo stesso fondo che avevi cercato a mano. Guarda i passi: il primo è lungo 0,45,
il quinto 0,01. Si accorciano da soli.
</details>

**Passo 2.** Scommessa: con un passo dieci volte più piccolo, dove arriva in 5 mosse?

```
python3 lessons/03-training/lesson.py --lr 0.001 --steps 5
```

<details><summary>Atteso</summary>

```
  step   0  w =     0.0000  loss =      17.1075
  step   1  w =     0.0453  loss =      15.1170
  step   2  w =     0.0879  loss =      13.3581
  step   3  w =     0.1279  loss =      11.8040
  step   4  w =     0.1655  loss =      10.4308
  step   5  w =     0.2009  loss =       9.2175
```

Scende, ma a passettini. Arriverebbe, con molta più pazienza (prova `--steps 200`).
</details>

**Passo 3.** Scommessa: e con un passo più grande, 0,04? Più veloce?

```
python3 lessons/03-training/lesson.py --lr 0.04 --steps 6
```

<details><summary>Atteso</summary>

```
  step   0  w =     0.0000  loss =      17.1075
  step   1  w =     1.8120  loss =      33.5242
  step   2  w =    -0.7248  loss =      65.7010
  step   3  w =     2.8267  loss =     128.7675
  step   4  w =    -2.1454  loss =     252.3777
  step   5  w =     4.8156  loss =     494.6539
  step   6  w =    -4.9298  loss =     969.5152
```

Esplode. Il passo è così lungo che salta dall'altra parte della valle, più in alto di dov'era; da lì la
pendenza è ancora più ripida, il salto dopo ancora più lungo. La loss raddoppia a ogni mossa.
</details>

**Passo 4.** Cerca il confine: prova 0,03.

```
python3 lessons/03-training/lesson.py --lr 0.03 --steps 6
```

<details><summary>Atteso</summary>

```
  step   0  w =     0.0000  loss =      17.1075
  step   1  w =     1.3590  loss =      10.9512
  step   2  w =     0.2718  loss =       7.0112
  step   3  w =     1.1416  loss =       4.4896
  step   4  w =     0.4458  loss =       2.8758
  step   5  w =     1.0024  loss =       1.8429
  step   6  w =     0.5571  loss =       1.1819
```

Rimbalza da un versante all'altro, ma ogni volta un po' più in basso: arriva, sprecando strada.
</details>

## La parola nuova

- **Addestramento** (*training*): ripetere «senti la pendenza, fai un passo in discesa» finché la loss non
  smette di scendere. Addestrare un modello enorme è la stessa riga, su miliardi di pesi alla volta.
- **Discesa del gradiente** (*gradient descent*): il nome di questo metodo.
- **Learning rate** (`lr`): la lunghezza del passo. Troppo piccolo non si arriva mai, troppo grande si
  esplode. È la prima manopola che chiunque addestri un modello impara a girare.
- **Passo** (*step*): una correzione del peso.

## Fatto quando…

Sai far arrivare il peso a 0,755 in tre modi (lento, giusto, a rimbalzi) e sai dire perché con 0,04 esplode.

## Dove siamo

Fine del capitolo **Argilla**. Hai un modello con un peso solo che impara dai dati. Tutto quello che viene
dopo è questo, con più pesi messi insieme in modo furbo. Prossimo capitolo, **Mattone**: il neurone.

← [Lezione 02](../02-slope/README.md)
