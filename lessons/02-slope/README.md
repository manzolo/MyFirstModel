# Lezione 02 · La pendenza

Capitolo **Argilla** · 🎬 video: non ancora girato · file: [`lesson.py`](lesson.py)

## Perché ci serve

Nella lezione 01 hai trovato il fondo della valle provando tanti pesi. Con un peso si può. Con un milione di
pesi no: non basterebbe la vita. Serve un modo per sapere, da dove sei, **da che parte si scende**.

## L'idea

Sei in montagna nella nebbia. Non vedi il fondovalle, ma coi piedi senti se il terreno scende a destra o a
sinistra, e quanto è ripido. Ti basta questo per scendere.

Coi numeri si fa uguale: sposto il peso di un pelo a destra e di un pelo a sinistra, e guardo di quanto
cambia la loss. Quel rapporto è la **pendenza**.

- pendenza **negativa**: andando a destra la loss scende → il peso deve **crescere**;
- pendenza **positiva**: andando a destra la loss sale → il peso deve **calare**;
- pendenza **zero**: sei sul fondo.

## Lo scriviamo

```python
def slope(w, eps=0.001):
    return (loss(w + eps) - loss(w - eps)) / (2 * eps)
```

`eps` è il «pelo»: un millesimo. Calcolo la loss un millesimo più in là e un millesimo più in qua, faccio la
differenza e divido per la distanza fra i due punti (due millesimi).

## Lo proviamo

**Passo 1.** La pendenza sotto il peso 0,5.

```
python3 lessons/02-slope/lesson.py
```

<details><summary>Atteso</summary>

```
w = 0.5  loss = 1.9575  slope = -15.300
  downhill is to the right: make w bigger
```

Negativa e bella ripida: siamo lontani dal fondo, e il fondo è a destra.
</details>

**Passo 2.** Scommessa: sotto il peso 1,0 la pendenza che segno avrà?

```
python3 lessons/02-slope/lesson.py --w 1.0
```

<details><summary>Atteso</summary>

```
w = 1.0  loss = 1.8075  slope = +14.700
  downhill is to the left: make w smaller
```

Positiva: siamo dall'altra parte della valle.
</details>

**Passo 3.** Avvicinati al fondo: 0,7.

```
python3 lessons/02-slope/lesson.py --w 0.7
```

<details><summary>Atteso</summary>

```
w = 0.7  loss = 0.0975  slope = -3.300
  downhill is to the right: make w bigger
```

Sempre a destra, ma molto meno ripido. **Più sei vicino al fondo, più la pendenza è piccola.** Tienilo a
mente: nella prossima lezione fa tutto il lavoro.
</details>

**Passo 4.** E sul fondo?

```
python3 lessons/02-slope/lesson.py --w 0.755
```

<details><summary>Atteso</summary>

```
w = 0.755  loss = 0.0067  slope = +0.000
  flat: this is the bottom of the valley
```
</details>

## La parola nuova

- **Gradiente**: la pendenza della loss rispetto ai pesi. Con un peso è un numero; con un milione di pesi è
  un milione di numeri, uno per peso, e ognuno dice «tu cresci», «tu cala».
- Il nostro modo di trovarla (spostare il peso di un pelo e guardare) è lento ma onesto: funziona sempre. Più
  avanti, nella lezione 07, ne costruiremo uno veloce (la *backpropagation*) e useremo questo per controllare
  che non sbagli.

## Fatto quando…

Dato un peso qualunque, sai dire dal segno della pendenza se deve crescere o calare, senza guardare la valle.

← [Lezione 01](../01-loss/README.md) · → [Lezione 03 · L'addestramento](../03-training/README.md)
