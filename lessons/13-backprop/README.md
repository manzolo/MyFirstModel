# Lezione 13 · La backpropagation

Capitolo **Muro** · [🎬 video](../../video/13-backprop.mp4) · [il codice](lesson.py)

## Dove siamo

Nella lezione 12 hai visto che la pendenza di ogni peso di **un neurone** si calcola facendo tornare
indietro la colpa dell'errore. Adesso facciamo lo stesso sulla **rete** della lezione 11. C'è un solo
passaggio nuovo: la colpa deve attraversare uno strato.

## L'idea

La rete lavora in due tempi.

**In avanti.** Gli interruttori entrano nei neuroni del primo strato, le loro risposte entrano nel neurone
finale, esce la risposta. Lungo la strada ci si **segna tutte le risposte intermedie**: serviranno.

**All'indietro.** Si parte dall'errore sulla risposta finale.

- Per il **neurone finale** è la lezione 12, tale e quale: colpa di partenza, indietro attraverso la sua
  sigmoide, divisa fra i suoi pesi in base ai suoi ingressi (che qui sono le risposte del primo strato).
- Poi il passaggio nuovo. Quanta colpa tocca a un **neurone del primo strato**? Dipende da quanto il
  neurone finale lo ha ascoltato, cioè dal **peso che li collega**. Peso grande: gli ha dato retta, tanta
  colpa. Peso vicino a zero: l'ha ignorato, quasi niente. In numeri: `colpa del finale × peso che li
  collega`.
- Arrivata lì, la colpa fa quello che sa: indietro attraverso la sigmoide di quel neurone, e divisa fra i
  suoi pesi in base agli interruttori.

![Una freccia va avanti per calcolare la risposta, una torna indietro per distribuire la colpa.](backprop.svg)

Questo è tutto. Si chiama **backpropagation**: «propagazione all'indietro» (dell'errore). Con dieci strati
si fa uguale: la colpa passa da uno strato a quello prima, ogni volta attraverso i pesi che li collegano.
Un giro in avanti e uno indietro, e si hanno **tutte** le pendenze, fossero anche miliardi.

È il motivo per cui le reti neurali si possono addestrare davvero.

## Il codice

```python
def slopes_by_backprop(weights, hidden_count):
    result = [0.0] * len(weights)
    final = 3 * hidden_count
    for inputs, truth in STAIRS:
        answer, hidden = network(weights, inputs, hidden_count)

        blame = 2 * (answer - truth) / len(STAIRS) * answer * (1 - answer)
        result[-1] += blame
        for h in range(hidden_count):
            result[final + h] += blame * hidden[h]

            blame_h = blame * weights[final + h] * hidden[h] * (1 - hidden[h])
            result[3 * h] += blame_h * inputs[0]
            result[3 * h + 1] += blame_h * inputs[1]
            result[3 * h + 2] += blame_h
    return result
```

`network(...)` è il giro in avanti: restituisce la risposta e quello che hanno detto i neuroni del primo
strato (`hidden`). `blame` è la colpa del neurone finale, come nella lezione 12. `blame_h` è la riga nuova:
la colpa del neurone `h` del primo strato, cioè quella del finale, per il peso che li collega
(`weights[final + h]`), attraverso la sua sigmoide. Le ultime tre righe la dividono fra i suoi due pesi e
il suo bias.

## Proviamo

**Passo 1.** Il controllo: le nove pendenze della rete nei due modi.

```
python3 lessons/13-backprop/lesson.py --check
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
le 9 pendenze della rete, pesi di partenza del seme 1
   peso   a tentativi   backpropagation
      1     -0.002075         -0.002075
      2     -0.000358         -0.000358
      3     -0.002268         -0.002268
      4     -0.003377         -0.003377
      5     -0.003850         -0.003850
      6     -0.006266         -0.006266
      7     -0.026011         -0.026011
      8     -0.018523         -0.018523
      9     -0.045467         -0.045467
  differenza più grande: 0.000000014
  calcoli della rete: 72 a tentativi, 4 con la backpropagation
```

Le due colonne coincidono. A tentativi la rete è stata calcolata 72 volte, con la backpropagation 4.
</details>

**Passo 2.** Addestriamo la rete con la backpropagation.

```
python3 lessons/13-backprop/lesson.py --method backprop
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
rete con 2 neuroni nel primo strato (9 pesi), pendenze: backpropagation, 3000 mosse
  interruttori   lampadina   la rete dice
  0  0           0             0.02
  0  1           1             0.98
  1  0           1             0.97
  1  1           0             0.02
  loss = 0.0006
  calcoli della rete durante l'addestramento: 12000
```

La luce delle scale, imparata come nella lezione 11, con 12000 calcoli della rete.
</details>

**Passo 3.** Lo stesso addestramento col metodo a tentativi.

```
python3 lessons/13-backprop/lesson.py --method nudge
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
rete con 2 neuroni nel primo strato (9 pesi), pendenze: a tentativi, 3000 mosse
  interruttori   lampadina   la rete dice
  0  0           0             0.02
  0  1           1             0.98
  1  0           1             0.97
  1  1           0             0.02
  loss = 0.0006
  calcoli della rete durante l'addestramento: 216000
```

Stesse risposte, 216000 calcoli: diciotto volte tanto.
</details>

**Passo 4.** Adesso una rete più grande: otto neuroni nel primo strato, 33 pesi. Prima con la
backpropagation…

```
python3 lessons/13-backprop/lesson.py --hidden 8 --method backprop
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
rete con 8 neuroni nel primo strato (33 pesi), pendenze: backpropagation, 3000 mosse
  interruttori   lampadina   la rete dice
  0  0           0             0.02
  0  1           1             0.98
  1  0           1             0.98
  1  1           0             0.02
  loss = 0.0004
  calcoli della rete durante l'addestramento: 12000
```

Ancora 12000 calcoli: il numero dei pesi è quasi quadruplicato e il lavoro è rimasto lo stesso.
</details>

**Passo 5.** …e poi a tentativi. Ci mette qualche secondo: lo senti.

```
python3 lessons/13-backprop/lesson.py --hidden 8 --method nudge
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
rete con 8 neuroni nel primo strato (33 pesi), pendenze: a tentativi, 3000 mosse
  interruttori   lampadina   la rete dice
  0  0           0             0.02
  0  1           1             0.98
  1  0           1             0.98
  1  1           0             0.02
  loss = 0.0004
  calcoli della rete durante l'addestramento: 792000
```

792000 calcoli, sessantasei volte la backpropagation, per lo stesso identico risultato. Con 33 pesi è
un'attesa di qualche secondo. Con un miliardo di pesi è la differenza fra «un giorno» e «mai».
</details>

## Cosa hai visto

- In una rete la colpa dell'errore passa da uno strato a quello prima attraverso i pesi che li collegano.
- Un giro in avanti e uno indietro danno tutte le pendenze.
- Il costo non cresce col numero dei pesi: per questo si possono addestrare reti enormi.

## Le parole nuove

- **Backpropagation** (*retropropagazione*): calcolare tutte le pendenze di una rete facendo tornare
  indietro l'errore, strato per strato.
- **Forward pass** e **backward pass**: il giro in avanti (calcolare la risposta) e quello all'indietro
  (distribuire la colpa).
- **Gradient check**: il controllo che hai fatto al passo 1, confrontare la backpropagation con le pendenze
  a tentativi. Chi scrive una rete a mano lo fa sempre.

## Fatto quando…

Sai dire perché un neurone del primo strato collegato al finale con un peso vicino a zero riceve poca colpa.

## Fine del capitolo Muro

Fermati un momento a guardare cosa hai in mano. Un **modello** fatto di **neuroni** in **strati**, con i suoi
**pesi** partiti a caso. Una **loss** che dice quanto sbaglia. La **backpropagation** che trova il
**gradiente**. La **discesa del gradiente** che corregge i pesi, col suo **learning rate**. Sono tutte le
parole che sentivi dire, e adesso le hai costruite una per una.

Un modello che scrive è fatto di questi stessi pezzi: molti di più, e disposti in un modo particolare. Nel
prossimo capitolo, **Casa**, diamo alla rete dei dati veri.

← [Lezione 12](../12-blame/README.md)
