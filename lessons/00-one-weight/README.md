# Lezione 00 · Un numero, un peso

Capitolo **Argilla** · 🎬 video: non ancora girato · file: [`lesson.py`](lesson.py)

## Perché ci serve

Un modello grande è fatto di miliardi di numeri. Prima di metterne insieme miliardi ne guardiamo **uno solo**,
e gli facciamo fare un mestiere vero.

## L'idea

Hai fatto quattro camminate. Di ognuna sai quanti passi hai fatto e quanti chilometri erano:

| passi (migliaia) | chilometri |
|---|---|
| 2 | 1,5 |
| 4 | 3,1 |
| 6 | 4,4 |
| 8 | 6,1 |

Vogliamo una macchinetta che, dati i passi, dica i chilometri. La più semplice che esista:

```
chilometri = peso × passi
```

Quel `peso` è **tutto** il modello. Un numero solo. Qui ha anche un significato che si tocca: è la lunghezza
del tuo passo, in metri. Ma il modello non lo sa: per lui è un numero da trovare.

I dati non sono perfetti (nessuno fa i passi tutti uguali): nessun peso li azzeccherà tutti e quattro. È
normale, ed è il motivo per cui nella prossima lezione ci servirà un modo per dire «quanto sbaglia».

## Lo scriviamo

```python
WALKS = [(2, 1.5), (4, 3.1), (6, 4.4), (8, 6.1)]

def predict(w, x):
    return w * x
```

`WALKS` sono i **dati**: quattro coppie (ingresso, risposta giusta). `predict` è il **modello**: prende il peso
`w` e l'ingresso `x`, restituisce la sua risposta. Il resto del file serve solo a stampare.

## Lo proviamo

**Passo 1.** Lancia il modello con il peso che ho messo io a caso, 0,5.

```
python3 lessons/00-one-weight/lesson.py
```

<details><summary>Atteso</summary>

```
weight w = 0.5
  2 thousand steps -> model 1.00 km, truth 1.50 km, off by -0.50
  4 thousand steps -> model 2.00 km, truth 3.10 km, off by -1.10
  6 thousand steps -> model 3.00 km, truth 4.40 km, off by -1.40
  8 thousand steps -> model 4.00 km, truth 6.10 km, off by -2.10
```

Sbaglia sempre per difetto: dice meno chilometri di quelli veri. Il peso è troppo piccolo.
</details>

**Passo 2.** Scommessa: con che peso si avvicina di più? Provane uno tuo.

```
python3 lessons/00-one-weight/lesson.py --w 0.8
```

<details><summary>Atteso (con 0,8)</summary>

```
weight w = 0.8
  2 thousand steps -> model 1.60 km, truth 1.50 km, off by +0.10
  4 thousand steps -> model 3.20 km, truth 3.10 km, off by +0.10
  6 thousand steps -> model 4.80 km, truth 4.40 km, off by +0.40
  8 thousand steps -> model 6.40 km, truth 6.10 km, off by +0.30
```

Molto meglio, ma ora sbaglia per eccesso: un po' troppo grande.
</details>

**Passo 3.** Prova ancora due o tre pesi fra 0,5 e 0,8 e tieni quello che ti sembra il migliore.

```
python3 lessons/00-one-weight/lesson.py --w 0.7
```

Ti accorgerai che decidere «a occhio» quale sia il migliore, guardando quattro righe, non è comodo.

## La parola nuova

- **Modello**: una formula con dentro dei numeri regolabili. Il nostro è `peso × ingresso`.
- **Peso** (*weight*): uno di quei numeri regolabili. Quando senti «un modello da 7 miliardi di parametri», sono
  7 miliardi di numeri come questo. **Parametro** è il nome generico; i pesi sono la gran parte dei parametri.
- **Dati**: gli esempi con la risposta giusta, da cui il peso si impara.

## Fatto quando…

Hai trovato a mano un peso che sbaglia meno di mezzo chilometro su tutte e quattro le camminate.

→ [Lezione 01 · L'errore](../01-loss/README.md)
