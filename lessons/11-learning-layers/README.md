# Lezione 11 · La rete impara da sola

Capitolo **Muro** · [🎬 video](../../video/11-learning-layers.mp4) · [il codice](lesson.py)

## Dove siamo

Nella lezione 10 una rete di tre neuroni ha fatto la luce delle scale, ma i pesi glieli avevo scritti io.
Con tre neuroni si può. Con tre milioni no. Adesso la rete quei pesi **se li trova da sola**, con lo stesso
metodo del capitolo Argilla.

## L'idea

Contiamo le manopole della rete: i due neuroni del primo strato hanno due pesi e un bias ciascuno (sei
numeri), il neurone finale altri due pesi e un bias (tre). In tutto **nove numeri**: sei pesi e tre
bias, che il programma per brevità chiama tutti «pesi».

Per addestrarla non serve nessuna idea nuova:

1. la loss è sempre quella: quanto sbaglia la rete sui quattro esempi;
2. per ognuno dei nove numeri si misura la pendenza, spostandolo di un pelo;
3. si correggono tutti e nove, ognuno contro la sua pendenza;
4. si ripete.

C'è una sola novità, ed è il punto di partenza. Finora partivamo da zero. Qui non si può: se i due neuroni
del primo strato partono identici, ricevono le stesse correzioni e **restano identici per sempre**, come
due gemelli che copiano. Per farli diventare diversi li facciamo partire da **numeri a caso**.

«A caso» per un computer vuol dire una sequenza che parte da un numero chiamato **seme** (*seed*). Stesso
seme, stessi numeri: così una prova si può ripetere uguale. Seme diverso, partenza diversa.

## Il codice

```python
def network(weights, inputs, hidden_count, activation=sigmoid):
    hidden = []
    for h in range(hidden_count):
        w1, w2, b = weights[3 * h: 3 * h + 3]
        hidden.append(activation(w1 * inputs[0] + w2 * inputs[1] + b))
    total = weights[-1]
    for h in range(hidden_count):
        total += weights[3 * hidden_count + h] * hidden[h]
    return activation(total)
```

Tutti i pesi della rete stanno in **un elenco solo**, in fila. Con due neuroni nel primo strato i posti sono
questi (Python conta partendo da 0):

| posti | a chi appartengono |
|---|---|
| 0, 1, 2 | primo neurone: due pesi e il bias |
| 3, 4, 5 | secondo neurone: due pesi e il bias |
| 6, 7 | neurone finale: un peso per ognuno dei due neuroni |
| 8 | neurone finale: il bias |

`weights[3 * h: 3 * h + 3]` vuol dire «i tre posti del neurone `h`»; `weights[-1]` vuol dire «l'ultimo
dell'elenco», cioè il bias finale. Il primo ciclo calcola i neuroni del primo strato, il secondo fa la
somma pesata del neurone finale. Tenere i pesi in fila serve alle pendenze, che sono il solito trucco
ripetuto per ogni numero dell'elenco:

```python
def slopes(weights, hidden_count, activation=sigmoid):
    result = []
    for i in range(len(weights)):
        up, down = list(weights), list(weights)
        up[i] += NUDGE
        down[i] -= NUDGE
        result.append((loss(up, hidden_count, activation) - loss(down, hidden_count, activation)) / (2 * NUDGE))
    return result
```

## Proviamo

**Passo 1.** Nove pesi a caso, tremila mosse.

```
python3 lessons/11-learning-layers/lesson.py --seed 1
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
rete con 2 neuroni nel primo strato: 9 pesi, seme 1, learning rate 2
  mossa     0   loss = 0.2597  ███████████████████████████████
  mossa   500   loss = 0.2468  ██████████████████████████████
  mossa  1000   loss = 0.0055  █
  mossa  1500   loss = 0.0019
  mossa  2000   loss = 0.0011
  mossa  2500   loss = 0.0008
  mossa  3000   loss = 0.0006
  interruttori   lampadina   la rete dice
  0  0           0             0.02
  0  1           1             0.98
  1  0           1             0.97
  1  1           0             0.02
  ha imparato
```

Guarda la loss: per le prime 500 mosse sembra ferma intorno a 0,25, il «boh» della lezione 10. Poi, di
colpo, crolla. La rete ha trovato da sola una combinazione di pesi che fa la luce delle scale. 

Le risposte sono giuste come quelle della lezione 10, ma **dentro** non è detto che i neuroni si facciano le stesse domande. «Almeno
uno?» e «tutti e due?» le avevamo scelte noi. Qui le abbiamo dato solo la risposta finale giusta, e lei si è organizzata a modo suo.
</details>

**Passo 2.** Cambia la partenza: seme 2.

```
python3 lessons/11-learning-layers/lesson.py --seed 2
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
rete con 2 neuroni nel primo strato: 9 pesi, seme 2, learning rate 2
  mossa     0   loss = 0.2512  ██████████████████████████████
  mossa   500   loss = 0.1330  ████████████████
  mossa  1000   loss = 0.1277  ███████████████
  mossa  1500   loss = 0.1266  ███████████████
  mossa  2000   loss = 0.1261  ███████████████
  mossa  2500   loss = 0.1259  ███████████████
  mossa  3000   loss = 0.1257  ███████████████
  interruttori   lampadina   la rete dice
  0  0           0             0.02
  0  1           1             0.50
  1  0           1             0.98
  1  1           0             0.50
  non ha imparato (prova un altro --seed, oppure --hidden 3)
```

Stavolta **non ce la fa**. Stesso metodo, stessi esempi, ma dopo 3000 mosse due risposte su quattro sono
ancora «boh», e la loss quasi non si muove più. Con tante manopole il paesaggio non è più una valle sola: ci
sono altipiani quasi piatti e conche che non sono il punto più basso, e da certe partenze ci si finisce
dentro.
</details>

**Passo 3.** Un rimedio: una rete un po' più grande, con un neurone in più nel primo strato.

```
python3 lessons/11-learning-layers/lesson.py --seed 2 --hidden 3
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
rete con 3 neuroni nel primo strato: 13 pesi, seme 2, learning rate 2
  mossa     0   loss = 0.2562  ███████████████████████████████
  mossa   500   loss = 0.0152  ██
  mossa  1000   loss = 0.0033
  mossa  1500   loss = 0.0017
  mossa  2000   loss = 0.0012
  mossa  2500   loss = 0.0009
  mossa  3000   loss = 0.0007
  interruttori   lampadina   la rete dice
  0  0           0             0.01
  0  1           1             0.97
  1  0           1             0.97
  1  1           0             0.03
  ha imparato
```

Con tre neuroni (13 pesi invece di 9) impara. Una rete un po' più grande del necessario di solito trova più
facilmente una strada per scendere.
</details>

**Passo 4.** E l'attivazione serve davvero? Togliamola a tutti i neuroni.

```
python3 lessons/11-learning-layers/lesson.py --seed 1 --activation none
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
rete con 2 neuroni nel primo strato: 9 pesi, seme 1, learning rate 0.05
  mossa     0   loss = 2.1745  ████████████████████████████████████████
  mossa   500   loss = 0.2500  ██████████████████████████████
  mossa  1000   loss = 0.2500  ██████████████████████████████
  mossa  1500   loss = 0.2500  ██████████████████████████████
  mossa  2000   loss = 0.2500  ██████████████████████████████
  mossa  2500   loss = 0.2500  ██████████████████████████████
  mossa  3000   loss = 0.2500  ██████████████████████████████
  interruttori   lampadina   la rete dice
  0  0           0             0.50
  0  1           1             0.50
  1  0           1             0.50
  1  1           0             0.50
  non ha imparato (prova un altro --seed, oppure --hidden 3)
```

Torna il «boh»: 0,50 a tutto. Senza attivazione, mettere neuroni in strati **non serve a niente**: una
somma di somme è ancora una somma, cioè ancora una riga dritta. È l'attivazione che permette agli strati
di fare qualcosa che un neurone solo non può.
</details>

## Cosa hai visto

- Una rete si addestra come un peso solo: loss, pendenze, mosse.
- Si parte da pesi a caso, e la partenza conta: a volte la discesa si blocca.
- Più neuroni aiutano. L'attivazione è indispensabile.

## Le parole nuove

- **Inizializzazione**: i valori di partenza dei pesi, scelti a caso.
- **Seme** (*seed*): il numero da cui parte la sequenza casuale. Fissarlo rende una prova ripetibile.
- **Minimo locale**: una conca che non è il punto più basso. La discesa può fermarsi lì, oppure rallentare quasi
  del tutto su un altopiano.

## Fatto quando…

Hai trovato un seme, diverso da 1, con cui la rete da due neuroni impara, e uno con cui non impara.

← [Lezione 10](../10-layers/README.md) · → [Lezione 12 · La colpa torna indietro](../12-blame/README.md)
