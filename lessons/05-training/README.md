# Lezione 05 · L'addestramento: il peso si corregge da solo

Capitolo **Argilla** · [🎬 video](../../video/05-training.mp4) · [il codice](lesson.py)

## Dove siamo

Abbiamo tutti i pezzi: un modello con un peso (01), un voto per il peso (02), e il modo di sapere da che
parte migliorare (04). Finora però la manopola l'hai sempre girata tu. In questa lezione **la gira il
computer**.

## L'idea

Nella nebbia: senti la pendenza, fai un passo in discesa. Risenti la pendenza, un altro passo. Avanti così
finché il terreno è piatto.

In numeri, una **mossa** è questa:

```
peso nuovo = peso vecchio − un pezzetto della pendenza
```

Il **meno** serve ad andare dalla parte opposta al segno della pendenza, come abbiamo visto nella lezione 04. Facciamo la prima
mossa a mano. Il peso è 0, la sua pendenza è −45,3, e il pezzetto è un centesimo: −0,453.

```
peso nuovo = 0 − (−0,453) = 0 + 0,453 = 0,453
```

Togliere −0,453 è come aggiungere 0,453: se ti tolgono un debito di 5 euro, è come averne 5 in più. Quindi il peso
**cresce**, e la loss **scende**, da 17,1 a 2,7. Se invece la pendenza è positiva si toglie davvero, e il peso cala.

E c'è un regalo. Lontano dal fondo la pendenza è grande, quindi le mosse sono lunghe. Vicino al fondo la
pendenza è piccola, quindi le mosse si accorciano **da sole**. Il peso rallenta e si ferma dove deve, senza
che nessuno gli dica «basta».

Ripetere questa mossa tante volte **è** l'addestramento. Non c'è altro.

## Il codice

```python
STEP_SIZE = 0.01

def train(weight, moves, step_size=STEP_SIZE):
    history = [(0, weight, loss(weight))]
    for move in range(1, moves + 1):
        weight = weight - step_size * slope(weight)
        history.append((move, weight, loss(weight)))
    return history
```

La riga che conta è una sola: `weight = weight - step_size * slope(weight)`. È la mossa scritta sopra.
`step_size` è il «pezzetto»: quanta parte della pendenza usare a ogni mossa. Per ora è fisso a 0,01; la
prossima lezione è tutta su quel numero. `history` serve solo a ricordare la strada, per stamparla.

## Proviamo

**Passo 1.** Parti dal peso più ignorante possibile, zero, e lascialo fare per 20 mosse.

```
python3 lessons/05-training/lesson.py --start 0 --moves 20
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected head=9 tail=2 -->
```
  mossa   0   peso =  0.0000   loss =  17.1075  █████████████████
  mossa   1   peso =  0.4530   loss =   2.7429  ███
  mossa   2   peso =  0.6342   loss =   0.4445
  mossa   3   peso =  0.7067   loss =   0.0768
  mossa   4   peso =  0.7357   loss =   0.0180
  mossa   5   peso =  0.7473   loss =   0.0085
  mossa   6   peso =  0.7519   loss =   0.0070
  mossa   7   peso =  0.7538   loss =   0.0068
  mossa   8   peso =  0.7545   loss =   0.0068
  ...
  mossa  19   peso =  0.7550   loss =   0.0068
  mossa  20   peso =  0.7550   loss =   0.0068
```

Guarda la colonna del peso: 0, poi 0,45, poi 0,63, 0,70… e si ferma a **0,755**. È lo stesso fondo che nella
lezione 03 avevi trovato provando 38 pesi. Stavolta nessuno ha guardato la valle: il peso è **cresciuto** da solo
da 0 a 0,755, e intanto la loss è **scesa** quasi a zero.
E guarda le mosse: la prima è lunga 0,45, la quinta 0,01. Si accorciano da sole.
</details>

**Passo 2.** E se partisse dall'altra parte della valle? Prova da 1,5.

```
python3 lessons/05-training/lesson.py --start 1.5 --moves 20
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected head=6 tail=2 -->
```
  mossa   0   peso =  1.5000   loss =  16.6575  █████████████████
  mossa   1   peso =  1.0530   loss =   2.6709  ███
  mossa   2   peso =  0.8742   loss =   0.4330
  mossa   3   peso =  0.8027   loss =   0.0750
  mossa   4   peso =  0.7741   loss =   0.0177
  mossa   5   peso =  0.7626   loss =   0.0085
  ...
  mossa  19   peso =  0.7550   loss =   0.0068
  mossa  20   peso =  0.7550   loss =   0.0068
```

Stavolta il peso **cala**, e arriva nello stesso punto: 0,755. Da qualunque parte parta, la pendenza lo
porta sul fondo.
</details>

**Passo 3.** Quante mosse servono davvero? Prova con 5.

```
python3 lessons/05-training/lesson.py --start 0 --moves 5
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
  mossa   0   peso =  0.0000   loss =  17.1075  █████████████████
  mossa   1   peso =  0.4530   loss =   2.7429  ███
  mossa   2   peso =  0.6342   loss =   0.4445
  mossa   3   peso =  0.7067   loss =   0.0768
  mossa   4   peso =  0.7357   loss =   0.0180
  mossa   5   peso =  0.7473   loss =   0.0085
```

Dopo 5 mosse è a 0,747: vicino, ma non arrivato. Addestrare «di più» vuol dire semplicemente fare più mosse.
</details>

Una cosa da sapere, che vale per tutte le lezioni: **ogni volta che premi Esegui si riparte da capo**. Il programma
non si ricorda i pesi trovati la volta prima. Due volte 5 mosse non fanno 10 mosse.

## Cosa hai visto

- Il computer ha trovato il peso giusto da solo, partendo da zero.
- Lo ha fatto ripetendo una mossa sola: un passetto contro la pendenza.
- In questa valle, che ha un fondo solo, si arriva nello stesso posto da qualunque parte si parta.

## Le parole nuove

- **Addestramento** (*training*): ripetere quella mossa finché la loss smette di scendere. Addestrare un
  modello enorme è la stessa identica riga, su miliardi di pesi alla volta.
- **Discesa del gradiente** (*gradient descent*): il nome tecnico di questo metodo.
- **Mossa** (in inglese *step*, o *iterazione*): una correzione dei pesi.

## Fatto quando…

Hai visto il peso arrivare a 0,755 partendo sia da 0 sia da 1,5.

← [Lezione 04](../04-slope/README.md) · → [Lezione 06 · La lunghezza della mossa](../06-learning-rate/README.md)
