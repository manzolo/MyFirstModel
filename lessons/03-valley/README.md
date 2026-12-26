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

Un modo per trovarlo c'è già: provarli tutti e tenere il migliore. Con un peso solo funziona, e nei primi tre
passi facciamo proprio così. Negli ultimi tre ci chiediamo cosa succederebbe se i pesi fossero due, poi tre, poi dieci.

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

Il peso giusto l'abbiamo trovato, provandoli. Allora perché non fare sempre così? Per capirlo aggiungiamo **un peso
solo**, e contiamo i tentativi.

A cosa servirebbe un secondo peso? Finora il modello guardava una cosa sola: quanti passi hai fatto. Ma in salita i passi
sono più corti. Un modello più attento potrebbe contare i passi in piano e quelli in salita separatamente, con una manopola per
ciascuno:

```
chilometri = peso1 × passi in piano + peso2 × passi in salita
```

Non lo costruiamo adesso (due manopole insieme arrivano nella lezione 07). Qui ci interessa solo una domanda: **quanti
tentativi** servono per trovarle tutte e due?

Pensa al lucchetto di una valigia, quello con le rotelle. Con una rotella sola provi le sue posizioni e hai finito. Con due
rotelle non basta provare prima l'una e poi l'altra: si apre solo con la **coppia** giusta. Quindi, per **ogni** posizione della
prima, devi provare **tutte** quelle della seconda. Le nostre manopole sono uguali: il peso migliore per il piano dipende da
quello che hai messo per la salita.

**Passo 4.** Due pesi, con 16 valori da provare per ciascuno, come nel passo 1.

```
python3 lessons/03-valley/lesson.py --how-many 2
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
16 valori da provare per ognuno di 2 pesi
tentativi necessari: 16 x 16 = 256
```

Non 16 + 16, ma **16 × 16**: sedici valori del secondo peso per ognuno dei sedici del primo. Da 16 tentativi siamo passati a
256, aggiungendo una manopola sola.
</details>

**Passo 5.** Un'altra manopola: tre pesi. Prima di premere, prova a dire quanto verrà.

```
python3 lessons/03-valley/lesson.py --how-many 3
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
16 valori da provare per ognuno di 3 pesi
tentativi necessari: 16 x 16 x 16 = 4096
```

Ancora per 16: più di quattromila. È la regola: **ogni peso in più moltiplica i tentativi per 16**.
</details>

**Passo 6.** Adesso dieci pesi. Sono ancora pochissimi.

```
python3 lessons/03-valley/lesson.py --how-many 10
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
16 valori da provare per ognuno di 10 pesi
tentativi necessari: 1099511627776
```

Più di mille miliardi di tentativi. E i modelli che scrivono hanno milioni o miliardi di pesi: provare tutte le combinazioni è
impossibile per qualunque computer. Ci serve un modo per scendere nella valle **senza guardarla tutta**. È la prossima
lezione, e per impararlo torniamo al nostro peso solo.
</details>

## Cosa hai visto

- La loss, guardata per tutti i pesi, ha la forma di una valle con un fondo.
- Il fondo è il peso migliore: 0,755.
- Ogni peso in più **moltiplica** i tentativi per 16: provarli tutti funziona solo se i pesi sono pochissimi.

## Le parole nuove

- **Minimo**: il fondo della valle, il punto dove la loss è la più bassa.
- **Ricerca esaustiva** (o «a forza bruta»): provare tutte le possibilità. È quello che abbiamo fatto qui, ed
  è quello che con tanti pesi non si può fare.

## Fatto quando…

Hai trovato 0,755 restringendo l'intervallo, e sai dire perché con due pesi i tentativi sono 16 × 16 e non 16 + 16.

← [Lezione 02](../02-loss/README.md) · → [Lezione 04 · La pendenza](../04-slope/README.md)
