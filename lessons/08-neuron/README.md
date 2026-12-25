# Lezione 08 · Il neurone

Capitolo **Mattone** · [🎬 video](../../video/08-neuron.mp4) · [il codice](lesson.py)

## Dove siamo

Il modello della lezione 07 guardava una cosa sola (le pizze) e aveva un peso e un bias. Ma quasi mai una
risposta dipende da una cosa sola. In questa lezione il modello guarda **più cose insieme**, e così
facendo diventa il pezzo con cui si costruisce tutto il resto: il neurone.

## L'idea

La pizzeria vende anche le bibite. Sugli scontrini adesso ci sono due quantità:

| pizze | bibite | pagato |
|---|---|---|
| 1 | 0 | 10,00 € |
| 2 | 1 | 19,50 € |
| 1 | 2 | 15,00 € |
| 3 | 2 | 29,00 € |

(nel file ce ne sono sette). La regola si allunga di un pezzo:

```
pagato = peso1 × pizze + peso2 × bibite + bias
```

**Ogni ingresso ha il suo peso.** Si moltiplica ogni ingresso per il suo peso, si somma tutto, si aggiunge
il bias. Questa operazione si chiama **somma pesata**, e l'oggetto che la fa è un **neurone**.

![Un neurone: ogni ingresso è moltiplicato per il suo peso, tutto viene sommato, si aggiunge il bias ed esce un numero.](neuron.svg)

Il nome viene dalle cellule del cervello, ma non farti impressionare: è una moltiplicazione e una somma. Con
due ingressi o con mille, il neurone fa sempre e solo questo.

E per addestrarlo? Come nella lezione 07: una pendenza per ogni peso (spostandone uno alla volta), una per
il bias, e a ogni mossa si correggono tutti.

## Il codice

```python
def neuron(weights, bias, inputs):
    total = bias
    for w, x in zip(weights, inputs):
        total += w * x
    return total
```

`weights` è l'elenco dei pesi, `inputs` l'elenco degli ingressi. Parto dal bias; poi prendo ogni peso col
suo ingresso (`zip` li accoppia: il primo col primo, il secondo col secondo), li moltiplico e li aggiungo
al totale. La stessa funzione va bene per due ingressi come per duemila.

## Proviamo

**Passo 1.** Lascia che il neurone impari dagli scontrini.

```
python3 lessons/08-neuron/lesson.py --moves 500
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
  mossa     0   w = [ 0.000,  0.000]   b =  0.000   loss =  501.1071
  mossa   100   w = [ 7.041,  2.541]   b =  2.821   loss =    0.0049
  mossa   200   w = [ 7.010,  2.510]   b =  2.956   loss =    0.0003
  mossa   300   w = [ 7.003,  2.503]   b =  2.989   loss =    0.0000
  mossa   400   w = [ 7.001,  2.501]   b =  2.997   loss =    0.0000
  mossa   500   w = [ 7.000,  2.500]   b =  2.999   loss =    0.0000

  per il modello: pizza 7.00 euro, bibita 2.50 euro, consegna 3.00 euro
```

Tre numeri da trovare, e li trova tutti: **pizza 7 euro, bibita 2,50, consegna 3**. Ha separato da solo
quanto pesa ogni cosa sul conto finale, guardando scontrini in cui pizze e bibite sono mescolate.
</details>

**Passo 2.** Ora la prova che conta: un ordine che **non ha mai visto**. Sei pizze e tre bibite non
compaiono in nessuno scontrino. (Il comando riparte da capo: riaddestra il neurone e poi gli fa la domanda.)

```
python3 lessons/08-neuron/lesson.py --moves 500 --pizzas 6 --drinks 3
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
  mossa     0   w = [ 0.000,  0.000]   b =  0.000   loss =  501.1071
  mossa   100   w = [ 7.041,  2.541]   b =  2.821   loss =    0.0049
  mossa   200   w = [ 7.010,  2.510]   b =  2.956   loss =    0.0003
  mossa   300   w = [ 7.003,  2.503]   b =  2.989   loss =    0.0000
  mossa   400   w = [ 7.001,  2.501]   b =  2.997   loss =    0.0000
  mossa   500   w = [ 7.000,  2.500]   b =  2.999   loss =    0.0000

  per il modello: pizza 7.00 euro, bibita 2.50 euro, consegna 3.00 euro
  ordine mai visto, 6 pizze e 3 bibite: il modello dice 52.50 euro
```

52,50 euro: 6 × 7 + 3 × 2,50 + 3. Giusto, senza averlo mai visto. È il motivo per cui si costruiscono i
modelli: non per ripetere gli esempi, ma per rispondere bene **a casi nuovi**.
</details>

**Passo 3.** Con poche mosse il listino è ancora sbagliato. Prova con 30, sullo stesso ordine.

```
python3 lessons/08-neuron/lesson.py --moves 30 --pizzas 6 --drinks 3
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
  mossa     0   w = [ 0.000,  0.000]   b =  0.000   loss =  501.1071
  mossa     6   w = [ 6.497,  3.309]   b =  2.339   loss =    1.6648
  mossa    12   w = [ 6.950,  2.832]   b =  2.392   loss =    0.1924
  mossa    18   w = [ 7.074,  2.685]   b =  2.441   loss =    0.0594
  mossa    24   w = [ 7.103,  2.636]   b =  2.486   loss =    0.0415
  mossa    30   w = [ 7.105,  2.615]   b =  2.527   loss =    0.0344

  per il modello: pizza 7.11 euro, bibita 2.61 euro, consegna 2.53 euro
  ordine mai visto, 6 pizze e 3 bibite: il modello dice 53.00 euro
```

Dopo 30 mosse i prezzi non sono ancora quelli veri, e anche il conto dell'ordine nuovo è sbagliato. Un
modello addestrato poco sbaglia sugli esempi **e** sui casi nuovi.
</details>

## Cosa hai visto

- Un neurone: tanti ingressi, un peso per ciascuno, una somma, un bias.
- Si addestra come tutto il resto: una pendenza per parametro.
- Qui il modello risponde bene anche a un ordine nuovo. Non succede da solo: per saperlo bisogna **provarlo su
  esempi tenuti da parte**, mai usati per correggere i pesi. Ci torneremo coi dati veri.

## Le parole nuove

- **Neurone**: il mattone delle reti neurali. Fa la somma pesata dei suoi ingressi e aggiunge il bias.
- **Somma pesata**: ogni ingresso per il suo peso, tutto sommato.
- **Generalizzare**: rispondere bene a casi nuovi, non presenti negli esempi. È lo scopo di tutto.

## Fatto quando…

Hai fatto calcolare al neurone il conto di un ordine scelto da te, e hai controllato a mano che sia giusto.

← [Lezione 07](../07-bias/README.md) · → [Lezione 09 · Sì o no](../09-activation/README.md)
