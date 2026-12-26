# Lezione 06 · La lunghezza della mossa

Capitolo **Argilla** · [🎬 video](../../video/06-learning-rate.mp4) · [il codice](lesson.py)

## Dove siamo

Nella lezione 05 il peso è arrivato da solo sul fondo della valle. Ogni mossa usava «un pezzetto» della pendenza, e
quel pezzetto era fisso: 0,01. L'avevo scelto io. Adesso lo scegli tu, e vediamo cosa succede quando è
sbagliato.

## L'idea

Quel numero si chiama **learning rate** (si abbrevia `lr`). La mossa è quella di prima:
`peso nuovo = peso vecchio − learning rate × pendenza`. Il meno decide il **verso**, il learning rate la **lunghezza**: a parità
di pendenza, più è grande e più la mossa è lunga.

- **Troppo piccolo**: passettini da formica. Si scende, ma servono migliaia di mosse.
- **Giusto**: poche mosse e sei sul fondo.
- **Troppo grande**: la mossa è così lunga che **salti dall'altra parte della valle**, e atterri più in alto
  di dove eri partito. Da lì la pendenza è ancora più ripida, il salto dopo è ancora più lungo. Invece di
  scendere, sali.

Di solito si sceglie provando, e il valore buono **cambia da un problema all'altro**: dipende dai dati e dal
modello. Qui 0,04 esplode; nelle prossime lezioni, con altri dati, useremo 0,05 e perfino 1. È la prima manopola che chiunque addestri un modello impara a
girare, ed è il motivo per cui un addestramento a volte «non parte» o «esplode».

## Il codice

L'unica cosa che cambia rispetto alla lezione 05: il pezzetto non è più fisso, arriva da fuori.

```python
def train(weight, moves, lr):
    history = [(0, weight, loss(weight))]
    for move in range(1, moves + 1):
        weight = weight - lr * slope(weight)
        history.append((move, weight, loss(weight)))
    return history
```

## Proviamo

**Passo 1.** Il valore di prima, 0,01, per avere il confronto.

```
python3 lessons/06-learning-rate/lesson.py --lr 0.01 --moves 20
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected head=7 tail=2 -->
```
  mossa    0   peso =       0.0000   loss =        17.1075  ██████████████
  mossa    1   peso =       0.4530   loss =         2.7429  ███
  mossa    2   peso =       0.6342   loss =         0.4445
  mossa    3   peso =       0.7067   loss =         0.0768
  mossa    4   peso =       0.7357   loss =         0.0180
  mossa    5   peso =       0.7473   loss =         0.0085
  mossa    6   peso =       0.7519   loss =         0.0070
  ...
  mossa   20   peso =       0.7550   loss =         0.0068
  arrivato sul fondo
```

Come nella lezione 05: in una decina di mosse è sul fondo.
</details>

**Passo 2.** Dieci volte più piccolo: 0,001.

```
python3 lessons/06-learning-rate/lesson.py --lr 0.001 --moves 20
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected head=5 tail=3 -->
```
  mossa    0   peso =       0.0000   loss =        17.1075  ██████████████
  mossa    1   peso =       0.0453   loss =        15.1170  ██████████████
  mossa    2   peso =       0.0879   loss =        13.3581  █████████████
  mossa    3   peso =       0.1279   loss =        11.8040  ████████████
  mossa    4   peso =       0.1655   loss =        10.4308  ██████████
  ...
  mossa   19   peso =       0.5220   loss =         1.6356  ██
  mossa   20   peso =       0.5360   loss =         1.4460  █
  la loss scende ma non è ancora sul fondo (0.0068)
```

Scende, ma a passettini: dopo 20 mosse è appena a 0,54 e la loss è ancora 1,4. Ci arriverebbe: cambia
`--moves` in 2000 e guarda.
</details>

**Passo 3.** Scommetti prima di premere: con 0,04, quattro volte più grande del valore buono, sarà più
veloce?

```
python3 lessons/06-learning-rate/lesson.py --lr 0.04 --moves 8
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
  mossa    0   peso =       0.0000   loss =        17.1075  ██████████████
  mossa    1   peso =       1.8120   loss =        33.5242  ██████████████
  mossa    2   peso =      -0.7248   loss =        65.7010  ██████████████
  mossa    3   peso =       2.8267   loss =       128.7675  ██████████████
  mossa    4   peso =      -2.1454   loss =       252.3777  ██████████████
  mossa    5   peso =       4.8156   loss =       494.6539  ██████████████
  mossa    6   peso =      -4.9298   loss =       969.5152  ██████████████
  mossa    7   peso =       8.7137   loss =      1900.2433  ██████████████
  mossa    8   peso =     -10.3872   loss =      3724.4703  ██████████████
  la loss è salita: mosse troppo lunghe
```

**Esplode.** Guarda il peso: 1,8, poi −0,7, poi 2,8, poi −2,1. Salta da un versante all'altro, ogni volta
più lontano. La loss raddoppia a ogni mossa. Un learning rate troppo alto non è «più veloce»: non
funziona proprio.

(Se provi con 2000 mosse, a un certo punto il peso si blocca su un numero assurdo, di quattordici cifre. Non è
guarito: è talmente grande che spostarlo «di un pelo» non cambia più niente, e la pendenza non si riesce a misurare.)
</details>

**Passo 4.** Cerca il confine: 0,03.

```
python3 lessons/06-learning-rate/lesson.py --lr 0.03 --moves 12
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
  mossa    0   peso =       0.0000   loss =        17.1075  ██████████████
  mossa    1   peso =       1.3590   loss =        10.9512  ███████████
  mossa    2   peso =       0.2718   loss =         7.0112  ███████
  mossa    3   peso =       1.1416   loss =         4.4896  ████
  mossa    4   peso =       0.4458   loss =         2.8758  ███
  mossa    5   peso =       1.0024   loss =         1.8429  ██
  mossa    6   peso =       0.5571   loss =         1.1819  █
  mossa    7   peso =       0.9133   loss =         0.7588  █
  mossa    8   peso =       0.6283   loss =         0.4881
  mossa    9   peso =       0.8563   loss =         0.3148
  mossa   10   peso =       0.6739   loss =         0.2039
  mossa   11   peso =       0.8199   loss =         0.1329
  mossa   12   peso =       0.7031   loss =         0.0875
  la loss scende ma non è ancora sul fondo (0.0068)
```

Rimbalza anche qui (1,36, poi 0,27, poi 1,14…), ma ogni rimbalzo è un po' più basso del precedente: ci
arriva, sprecando strada. Fra 0,03 e 0,04 c'è il confine fra «arriva» ed «esplode».
</details>

## Cosa hai visto

- Lo stesso addestramento può essere lento, giusto o esplodere: dipende solo dalla lunghezza della mossa.
- Un learning rate più alto non vuol dire imparare più in fretta.
- Il valore giusto si trova provando.

## Le parole nuove

- **Learning rate** (*tasso di apprendimento*, `lr`): il numero per cui si moltiplica la pendenza per avere la mossa.
- **Divergere**: quando la loss sale invece di scendere. È il segno di un learning rate troppo alto.
- **Convergere**: quando la loss scende e si ferma. È quello che vogliamo.

## Fatto quando…

Sai far arrivare il peso a 0,755 in tre modi (lento, giusto, a rimbalzi) e sai dire perché con 0,04 esplode.

## Fine del capitolo Argilla

Hai costruito, pezzo per pezzo, un modello che impara: una regola con un peso, un voto, una pendenza, una
mossa ripetuta. **Tutto quello che viene dopo è questo**, con più pesi messi insieme in modo furbo. Nel
prossimo capitolo, **Mattone**, i pesi diventano due, poi tre: nasce il neurone.

← [Lezione 05](../05-training/README.md) · → [Lezione 07 · Due manopole](../07-bias/README.md)
