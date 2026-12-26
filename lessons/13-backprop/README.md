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

- Per il **neurone finale** è la lezione 12, tale e quale. I suoi ingressi, qui, sono le risposte del primo strato.
- Poi la tappa nuova: passare dal neurone finale a un **neurone del primo strato**. È un altro ingranaggio della fila, e conta
  quanto il **peso che li collega**: `colpa del finale × peso che li collega`. Peso grande: quel neurone ha contato molto, e gli
  torna tanta colpa. Peso vicino a zero: quasi niente. Peso negativo: spingeva al contrario, e la colpa **cambia segno**.
- Arrivata lì, la colpa fa quello che sa: attraversa la sigmoide di quel neurone, e arriva ai suoi pesi moltiplicata per i suoi
  ingressi, gli interruttori.

Attento a non confondere due numeri: il **peso** è la manopola com'è adesso, e qui si legge soltanto; la **pendenza** è quello che
stiamo calcolando. I pesi si correggono dopo, tutti insieme, a giro finito.

![Una freccia va avanti per calcolare la risposta, una torna indietro per distribuire la colpa.](backprop.svg)

Coi numeri. La colpa del finale, già passata per la sua sigmoide, è 0,04. Il peso che lo collega al neurone A è −2: tornando
indietro diventa 0,04 × −2 = −0,08. Il neurone A aveva risposto 0,5, quindi la sua sigmoide moltiplica per 0,5 × 0,5 = 0,25: resta
−0,02. Se i suoi ingressi erano 1 e 0, il primo peso prende −0,02, il secondo 0, il bias −0,02.

Si chiama **backpropagation**: «propagazione all'indietro» (dell'errore). Con più strati si ripete: la colpa passa
da uno strato a quello prima, attraverso i pesi che li collegano. Una sola aggiunta: se un neurone è ascoltato da
**più** neuroni dello strato dopo, gli tornano più colpe, una per collegamento, e si **sommano**. Un giro in
avanti e uno indietro, e si hanno **tutte** le pendenze, fossero anche miliardi.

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

Le due colonne coincidono in tutte le cifre stampate: la differenza più grande è di pochi miliardesimi, perché il
metodo a tentativi è una stima. A tentativi la rete è stata calcolata 72 volte, con la backpropagation 4.
</details>

**Passo 2.** Addestriamo la rete con la backpropagation.

```
python3 lessons/13-backprop/lesson.py --method backprop
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
2 neuroni nel primo strato, 9 pesi, 3000 mosse
pendenze: backpropagation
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
2 neuroni nel primo strato, 9 pesi, 3000 mosse
pendenze: a tentativi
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
8 neuroni nel primo strato, 33 pesi, 3000 mosse
pendenze: backpropagation
  interruttori   lampadina   la rete dice
  0  0           0             0.02
  0  1           1             0.98
  1  0           1             0.98
  1  1           0             0.02
  loss = 0.0004
  calcoli della rete durante l'addestramento: 12000
```

Ancora 12000 giri in avanti, uno per esempio a ogni mossa, anche se i pesi sono quasi quadruplicati. Attenzione:
ogni giro adesso è un po' più lungo, perché la rete è più grande. Quello che **non** cresce è il numero dei giri.
</details>

**Passo 5.** …e poi a tentativi. Ci mette qualche secondo: lo senti.

```
python3 lessons/13-backprop/lesson.py --hidden 8 --method nudge
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
8 neuroni nel primo strato, 33 pesi, 3000 mosse
pendenze: a tentativi
  interruttori   lampadina   la rete dice
  0  0           0             0.02
  0  1           1             0.98
  1  0           1             0.98
  1  1           0             0.02
  loss = 0.0004
  calcoli della rete durante l'addestramento: 792000
```

792000 giri in avanti, sessantasei volte tanti, per lo stesso risultato. Qui il numero dei giri cresce coi pesi:
due per ogni peso, per ogni esempio, a ogni mossa. Con 33 pesi è un'attesa di qualche secondo. Con un miliardo
di pesi non finirebbe mai.
</details>

## Cosa hai visto

- In una rete la colpa dell'errore passa da uno strato a quello prima attraverso i pesi che li collegano.
- Un giro in avanti e uno indietro danno tutte le pendenze.
- Una rete più grande costa di più a ogni giro, ma i giri restano sempre uno avanti e uno indietro. A tentativi ne
  servirebbero due per ogni peso: per questo senza backpropagation le reti grandi non si addestrerebbero.

## Le parole nuove

- **Backpropagation** (*retropropagazione*): calcolare tutte le pendenze di una rete facendo tornare
  indietro l'errore, strato per strato.
- **Forward pass** e **backward pass**: il giro in avanti (calcolare la risposta) e quello all'indietro
  (distribuire la colpa).
- **Gradient check**: il controllo che hai fatto al passo 1, confrontare la backpropagation con le pendenze
  a tentativi. Chi scrive una rete a mano lo fa sempre.

## Fatto quando…

Sai dire perché un neurone del primo strato collegato al finale con un peso vicino a zero riceve poca colpa.

← [Lezione 12](../12-blame/README.md) · → [Lezione 14 · Rimonta tu i pezzi](../14-workbench/README.md)
