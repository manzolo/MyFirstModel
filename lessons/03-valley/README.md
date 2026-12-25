# Lezione 03 · La valle

Capitolo **Argilla** · [🎬 video](../../video/03-valley.mp4) · [il codice](lesson.py)

## Dove siamo

Abbiamo un modello con un peso (lezione 01) e un voto per ogni peso, la loss (lezione 02). Finora i pesi li
hai provati uno alla volta. Adesso li guardiamo **tutti insieme**, per vedere che forma ha il problema.

## L'idea

Prendiamo tanti pesi in fila, da 0 a 1,5, e per ognuno calcoliamo la loss. Se disegniamo il risultato viene
fuori questo:

![La loss per ogni peso disegna una valle: alta ai lati, col fondo a 0,755.](valley.svg)

Una **valle**. Ai lati la loss è alta (pesi troppo piccoli o troppo grandi), in mezzo c'è un punto dove è la
più bassa possibile. Tutto quello che si intende con «addestrare un modello» è **arrivare in fondo a questa
valle**.

Un modo per trovarlo c'è già: provarli tutti e tenere il migliore. Con un peso solo funziona. Alla fine
della lezione vedrai perché con tanti pesi non si può fare, e perché ci servirà un'idea più furba.

## Il codice

```python
def scan(start, stop, step):
    rows = []
    count = round((stop - start) / step) + 1
    for i in range(count):
        weight = round(start + i * step, 10)
        rows.append((weight, loss(weight)))
    return rows
```

Parto da `start`, vado avanti di `step` in `step` fino a `stop`, e per ogni peso mi segno la sua loss. Niente
di nuovo: è la loss della lezione 02, calcolata tante volte di seguito.

## Proviamo

**Passo 1.** La valle intera: sedici pesi da 0 a 1,5.

```
python3 lessons/03-valley/lesson.py --from 0 --to 1.5 --step 0.1
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
  peso 0      loss  17.1075  ████████████████████████████
  peso 0.1    loss  12.8775  █████████████████████
  peso 0.2    loss   9.2475  ███████████████
  peso 0.3    loss   6.2175  ██████████
  peso 0.4    loss   3.7875  ██████
  peso 0.5    loss   1.9575  ███
  peso 0.6    loss   0.7275  █
  peso 0.7    loss   0.0975
  peso 0.8    loss   0.0675     <- il più basso
  peso 0.9    loss   0.6375  █
  peso 1      loss   1.8075  ███
  peso 1.1    loss   3.5775  ██████
  peso 1.2    loss   5.9475  ██████████
  peso 1.3    loss   8.9175  ███████████████
  peso 1.4    loss  12.4875  ████████████████████
  peso 1.5    loss  16.6575  ███████████████████████████
```

Ogni riga è un peso; la striscia è lunga quanto la sua loss. Piega la testa a sinistra: è la valle del
disegno. Il più basso dei sedici è 0,8. Ma il vero fondo potrebbe stare fra una riga e l'altra.
</details>

**Passo 2.** Avviciniamoci: guarda solo fra 0,7 e 0,8, a passettini di 0,01.

```
python3 lessons/03-valley/lesson.py --from 0.7 --to 0.8 --step 0.01
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
  peso 0.7    loss   0.0975  ████████████████████████████
  peso 0.71   loss   0.0675  ███████████████████
  peso 0.72   loss   0.0435  ████████████
  peso 0.73   loss   0.0255  ███████
  peso 0.74   loss   0.0135  ████
  peso 0.75   loss   0.0075  ██   <- il più basso
  peso 0.76   loss   0.0075  ██
  peso 0.77   loss   0.0135  ████
  peso 0.78   loss   0.0255  ███████
  peso 0.79   loss   0.0435  ████████████
  peso 0.8    loss   0.0675  ███████████████████
```

Abbiamo ingrandito il fondo della valle (le strisce ripartono lunghe perché si adattano all'intervallo).
Adesso il migliore è fra 0,75 e 0,76, che hanno la stessa loss: il fondo sta proprio in mezzo.
</details>

**Passo 3.** Ancora più vicino: fra 0,75 e 0,76, a passettini di 0,001.

```
python3 lessons/03-valley/lesson.py --from 0.75 --to 0.76 --step 0.001
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
  peso 0.75   loss   0.0075  ████████████████████████████
  peso 0.751  loss   0.0072  ███████████████████████████
  peso 0.752  loss   0.0070  ██████████████████████████
  peso 0.753  loss   0.0069  ██████████████████████████
  peso 0.754  loss   0.0068  █████████████████████████
  peso 0.755  loss   0.0067  █████████████████████████   <- il più basso
  peso 0.756  loss   0.0068  █████████████████████████
  peso 0.757  loss   0.0069  ██████████████████████████
  peso 0.758  loss   0.0070  ██████████████████████████
  peso 0.759  loss   0.0072  ███████████████████████████
  peso 0.76   loss   0.0075  ████████████████████████████
```

Eccolo: **0,755**, con una loss di circa 0,00675 (i programmi ne stampano quattro cifre: a volte leggerai
0,0067, a volte 0,0068, ma è lo stesso fondo). Il passo medio di chi ha fatto quelle camminate è di 75 centimetri e mezzo. Nessuno
l'ha scritto: è venuto fuori dagli esempi.
</details>

**Passo 4.** Per trovarlo abbiamo fatto 16 + 11 + 11 tentativi. Poco male, con un peso solo. Ma un modello
vero ha tanti pesi, e vanno provati **in tutte le combinazioni**. Quanti tentativi servono con 3 pesi?

```
python3 lessons/03-valley/lesson.py --how-many 3
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
16 valori da provare per ognuno di 3 pesi
tentativi necessari: 4096
```

Sedici valori per il primo peso, per sedici del secondo, per sedici del terzo: già più di quattromila. Ora
metti 10 nella casella. Poi 1000. Un modello piccolo ha milioni di pesi: provarli tutti non basterebbe la
vita dell'universo. Ci serve un modo per scendere nella valle **senza guardarla tutta**.
</details>

## Cosa hai visto

- La loss, guardata per tutti i pesi, ha la forma di una valle con un fondo.
- Il fondo è il peso migliore: 0,755.
- Provare tutti i pesi funziona solo se sono pochissimi.

## Le parole nuove

- **Minimo**: il fondo della valle, il punto dove la loss è la più bassa.
- **Ricerca esaustiva** (o «a forza bruta»): provare tutte le possibilità. È quello che abbiamo fatto qui, ed
  è quello che con tanti pesi non si può fare.

## Fatto quando…

Hai trovato 0,755 restringendo l'intervallo, e hai visto quanti tentativi servirebbero con 1000 pesi.

← [Lezione 02](../02-loss/README.md) · → [Lezione 04 · La pendenza](../04-slope/README.md)
