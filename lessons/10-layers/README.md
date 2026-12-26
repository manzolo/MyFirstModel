# Lezione 10 · Un neurone non basta

Capitolo **Muro** · [🎬 video](../../video/10-layers.mp4) · [il codice](lesson.py)

## Dove siamo

Il neurone della lezione 09 ha imparato gli interruttori in serie e quelli in parallelo. Sembra che possa
imparare qualunque cosa. Non è così: c'è un circuito che hai in casa e che un neurone solo **non può**
imparare. Vediamo perché, e come se ne esce.

## L'idea

La **luce delle scale**: un interruttore in fondo, uno in cima. La lampadina è accesa quando i due
interruttori sono in posizioni **diverse**; se li metti uguali, si spegne.

| interruttore 1 | interruttore 2 | lampadina |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

Perché un neurone non ce la fa? Disegniamo le quattro combinazioni come punti, gialli se la lampadina è
accesa:

![Tre riquadri con le quattro posizioni dei due interruttori. In serie e in parallelo una retta separa le accese dalle spente; nella luce delle scale no.](one-line.svg)

Attento: questo disegno non è la valle. Qui i due lati sono i **due interruttori**, e ogni punto è una combinazione.

Da dove viene la riga? Il neurone fa la sua somma pesata. Se è positiva, la sigmoide risponde più di 0,5: «sì». Se è negativa,
risponde meno di 0,5: «no». In mezzo ci sono i punti dove la somma fa zero, e quei punti stanno tutti su una **riga dritta**: è il
confine fra il sì e il no. Cambiare pesi e bias vuol dire solo spostare la riga, o inclinarla.

Per la serie e il parallelo una riga basta. Per la luce delle scale no: i due punti gialli stanno agli angoli opposti, e nessuna
riga dritta li separa dai bianchi.

Come lo risolverebbe un elettricista? A pezzi. «La lampadina è accesa se **almeno uno** è chiuso, ma **non
tutti e due**.» Sono due domande che un neurone sa fare (la prima è il parallelo, la seconda la serie!),
più una terza che le combina.

Allora usiamo **tre neuroni**: due guardano gli interruttori e rispondono alle due domande; il terzo non
guarda gli interruttori, guarda **le risposte dei primi due**.

![Due interruttori entrano in due neuroni del primo strato, che entrano in un neurone finale.](layers.svg)

I neuroni che lavorano fianco a fianco formano uno **strato**. Più strati uno dopo l'altro formano una
**rete neurale**. È tutto qui: neuroni che guardano le risposte di altri neuroni.

In questa lezione i pesi dei tre neuroni li ho scelti **io, a mano**, per far vedere che una rete così
*può* fare la luce delle scale. Nella prossima li troverà da sola.

## Il codice

```python
AT_LEAST_ONE = ([10, 10], -5)    # sì se almeno un interruttore è chiuso
BOTH = ([10, 10], -15)           # sì solo se sono chiusi tutti e due
FINAL = ([10, -10], -5)          # sì se «almeno uno» dice sì e «tutti e due» dice no

def network(inputs):
    hidden = [neuron(AT_LEAST_ONE[0], AT_LEAST_ONE[1], inputs),
              neuron(BOTH[0], BOTH[1], inputs)]
    return neuron(FINAL[0], FINAL[1], hidden), hidden
```

Ogni riga in alto è un neurone: i suoi due pesi e il suo bias. `network` calcola prima i due neuroni del
primo strato (`hidden`), poi dà **le loro risposte** in ingresso al neurone finale. Il neurone è sempre
quello della lezione 09.

## Proviamo

**Passo 1.** Prima il neurone solo, addestrato per 2000 mosse sulla luce delle scale.

```
python3 lessons/10-layers/lesson.py --single
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
un neurone solo, dopo 2000 mosse di addestramento
  interruttori   lampadina   il neurone dice
  0  0           0             0.50
  0  1           1             0.50
  1  0           1             0.50
  1  1           0             0.50
  loss = 0.2500   (non scende sotto 0.25: risponde «boh» a tutto)
```

Risponde 0,50 a tutto: «boh». Non è questione di mosse o di learning rate: è il meglio che una riga dritta
possa fare con quei quattro punti. La loss resta inchiodata a 0,25.
</details>

**Passo 2.** Ora la rete di tre neuroni, coi pesi scelti a mano.

```
python3 lessons/10-layers/lesson.py
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
tre neuroni in due strati, pesi scelti a mano
  interruttori   lampadina   la rete dice
  0  0           0             0.01
  0  1           1             0.99
  1  0           1             0.99
  1  1           0             0.01
```

0,01 – 0,99 – 0,99 – 0,01: la luce delle scale, giusta. Tre neuroni insieme fanno quello che uno solo non
può fare.
</details>

**Passo 3.** Guardiamo dentro: cosa dicono i due neuroni del primo strato?

```
python3 lessons/10-layers/lesson.py --inside
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
tre neuroni in due strati, pesi scelti a mano
  interruttori   almeno uno?   tutti e due?   la rete dice   lampadina
  0  0             0.01          0.00           0.01        0
  0  1             0.99          0.01           0.99        1
  1  0             0.99          0.01           0.99        1
  1  1             1.00          0.99           0.01        0
```

Leggi l'ultima riga, quella con tutti e due chiusi: «almeno uno?» dice sì (1,00), ma anche «tutti e due?»
dice sì (0,99), e il neurone finale conclude: spenta. Il primo strato ha **trasformato il problema** in uno
più facile, che il neurone finale sa risolvere.
</details>

## Cosa hai visto

- Un neurone solo sa tirare una riga dritta, e certi problemi non si separano con una riga.
- Più neuroni in strati ci riescono: il primo strato prepara, il secondo decide.
- Una rete neurale è questo: neuroni che prendono in ingresso le risposte di altri neuroni.

## Le parole nuove

- **Strato** (*layer*): un gruppo di neuroni che guardano gli stessi ingressi.
- **Strato nascosto** (*hidden layer*): uno strato che sta in mezzo: le sue risposte non le vede nessuno da
  fuori, servono solo allo strato dopo.
- **Rete neurale**: neuroni organizzati in strati, uno dopo l'altro.
- **XOR**: il nome che gli informatici danno al circuito della luce delle scale («o l'uno o l'altro, ma non
  tutti e due»). È l'esempio classico di cosa un neurone solo non sa fare.

## Fatto quando…

Sai spiegare, guardando la tabella del passo 3, perché con tutti e due gli interruttori chiusi la rete
risponde «spenta».

← [Lezione 09](../09-activation/README.md) · → [Lezione 11 · La rete impara da sola](../11-learning-layers/README.md)
