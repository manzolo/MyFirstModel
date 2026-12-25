# Lezione 07 · Due manopole: il peso e il bias

Capitolo **Mattone** · [🎬 video](../../video/07-bias.mp4) · [il codice](lesson.py)

## Dove siamo

Nel capitolo Argilla il modello aveva un numero solo da regolare. Funzionava perché il problema era
semplicissimo: zero passi, zero chilometri. Adesso prendiamo un problema dove **una manopola sola non
basta**, e ne aggiungiamo una seconda.

## L'idea

Una pizzeria fa consegne a domicilio. Hai quattro scontrini:

| pizze | pagato |
|---|---|
| 1 | 10 € |
| 2 | 17 € |
| 3 | 24 € |
| 5 | 38 € |

Vogliamo un modello che, date le pizze, dica quanto si paga. Proviamo con la regola del capitolo scorso,
`pagato = peso × pizze`. Non torna: una pizza 10 euro, ma due pizze 17, non 20. C'è qualcosa che si paga
**comunque**, una volta sola: la consegna.

Allora la regola ha bisogno di **due** buchi:

```
pagato = peso × pizze + bias
```

Il **peso** è quanto costa ogni pizza in più. Il **bias** è quello che si paga anche con zero pizze: il
punto di partenza. Sono due manopole, e il modello deve trovarle tutte e due.

Come? **Esattamente come prima.** Ogni manopola ha la sua pendenza: sposto di un pelo il peso tenendo fermo
il bias, e vedo come cambia la loss; poi sposto di un pelo il bias tenendo fermo il peso. A ogni mossa le
correggo tutte e due, ognuna contro la propria pendenza. L'elenco delle due pendenze è il **gradiente**.

Da qui in avanti uso i nomi corti che usano tutti: `x` è l'ingresso (le pizze), `w` il peso (da *weight*),
`b` il bias.

## Il codice

```python
def predict(w, b, x):
    return w * x + b

def slopes(w, b):
    slope_w = (loss(w + NUDGE, b) - loss(w - NUDGE, b)) / (2 * NUDGE)
    slope_b = (loss(w, b + NUDGE) - loss(w, b - NUDGE)) / (2 * NUDGE)
    return slope_w, slope_b
```

`predict` è la regola coi due buchi. `slopes` calcola le due pendenze: nella prima riga si muove solo `w`,
nella seconda solo `b`. L'addestramento è quello della lezione 05, con due righe di correzione invece di
una.

## Proviamo

**Passo 1.** Prima il modello vecchio, con una manopola sola: il bias resta fermo a zero.

```
python3 lessons/07-bias/lesson.py --no-bias
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
  mossa     0   w =   0.000   b =   0.000   loss =  602.2500
  mossa    50   w =   7.846   b =   0.000   loss =    2.0192
  mossa   100   w =   7.846   b =   0.000   loss =    2.0192
  mossa   150   w =   7.846   b =   0.000   loss =    2.0192
  mossa   200   w =   7.846   b =   0.000   loss =    2.0192
  mossa   250   w =   7.846   b =   0.000   loss =    2.0192
  mossa   300   w =   7.846   b =   0.000   loss =    2.0192

  pizze   pagato   il modello dice
      1    10.00              7.85
      2    17.00             15.69
      3    24.00             23.54
      5    38.00             39.23

  per il modello: una pizza costa 7.85 euro, la consegna 0.00 euro
```

Il peso si ferma a 7,85 e la loss non scende sotto 2. Guarda la tabella: per una pizza dice 7,85 invece di
10, per cinque dice 39,23 invece di 38. Sbaglia tutti gli scontrini, e più mosse non servirebbero: **con
una manopola sola questo problema non si risolve**.
</details>

**Passo 2.** Adesso con tutte e due le manopole.

```
python3 lessons/07-bias/lesson.py --moves 300
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
  mossa     0   w =   0.000   b =   0.000   loss =  602.2500
  mossa    50   w =   7.092   b =   2.682   loss =    0.0227
  mossa   100   w =   7.032   b =   2.889   loss =    0.0028
  mossa   150   w =   7.011   b =   2.961   loss =    0.0003
  mossa   200   w =   7.004   b =   2.986   loss =    0.0000
  mossa   250   w =   7.001   b =   2.995   loss =    0.0000
  mossa   300   w =   7.000   b =   2.998   loss =    0.0000

  pizze   pagato   il modello dice
      1    10.00             10.00
      2    17.00             17.00
      3    24.00             24.00
      5    38.00             38.00

  per il modello: una pizza costa 7.00 euro, la consegna 3.00 euro
```

Guarda `w` e `b` muoversi insieme, e la loss scendere quasi a zero (0,0000 vuol dire «più piccolo di quello che
stampiamo»: il bias è 2,998, non proprio 3). Arrotondando, il modello dice: **7 euro a pizza, 3
euro di consegna**. Controlla sugli scontrini: 7 + 3 = 10, 14 + 3 = 17. Nessuno gli ha detto il listino:
l'ha ricostruito da quattro scontrini.
</details>

**Passo 3.** Con poche mosse il lavoro resta a metà. Prova con 20.

```
python3 lessons/07-bias/lesson.py --moves 20
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
  mossa     0   w =   0.000   b =   0.000   loss =  602.2500
  mossa     3   w =   7.247   b =   2.148   loss =    0.1632
  mossa     6   w =   7.231   b =   2.200   loss =    0.1439
  mossa     9   w =   7.217   b =   2.249   loss =    0.1269
  mossa    12   w =   7.203   b =   2.294   loss =    0.1119
  mossa    15   w =   7.191   b =   2.338   loss =    0.0986
  mossa    18   w =   7.179   b =   2.378   loss =    0.0870
  mossa    20   w =   7.172   b =   2.403   loss =    0.0800

  pizze   pagato   il modello dice
      1    10.00              9.58
      2    17.00             16.75
      3    24.00             23.92
      5    38.00             38.26

  per il modello: una pizza costa 7.17 euro, la consegna 2.40 euro
```

Il peso è già vicino a 7, ma il bias è ancora indietro: le due manopole non imparano alla stessa velocità.
È normale. Servono più mosse perché arrivino tutte e due.
</details>

## Cosa hai visto

- Certi problemi non si risolvono con un peso solo: serve un punto di partenza, il bias.
- Con due manopole non cambia niente nel metodo: una pendenza per ciascuna, e si correggono insieme.
- Il modello ha ritrovato il listino della pizzeria dai soli scontrini.

## Le parole nuove

- **Bias**: il numero che il modello somma alla fine, qualunque sia l'ingresso. È un parametro come il peso:
  si impara nello stesso modo.
- **Gradiente**: adesso si vede perché ha un nome suo. È l'elenco delle pendenze, una per ogni parametro.
  Qui sono due; in un modello grande sono miliardi.

## Fatto quando…

Hai visto che senza bias la loss si ferma a 2, e con il bias il modello trova 7 e 3.

← [Lezione 06](../06-learning-rate/README.md) · → [Lezione 08 · Il neurone](../08-neuron/README.md)
