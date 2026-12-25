# Lezione 09 · Sì o no: l'attivazione

Capitolo **Mattone** · [🎬 video](../../video/09-activation.mp4) · [il codice](lesson.py)

## Dove siamo

Il neurone della lezione 08 rispondeva con una **quantità**: tanti euro. Ma moltissime domande vogliono
un'altra risposta: **sì o no**. Questa mail è spam? In questa foto c'è un gatto? Al neurone manca un
ultimo pezzo per saper rispondere così.

## L'idea

Prendiamo il «sì o no» più semplice che esista: una lampadina e due interruttori **in serie**, uno dopo
l'altro sullo stesso filo. La lampadina si accende solo se sono chiusi **tutti e due**.

Scriviamo 1 per «interruttore chiuso» o «lampadina accesa», 0 per «aperto» o «spenta». Gli esempi sono
quattro, tutte le combinazioni:

| interruttore 1 | interruttore 2 | lampadina |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

Se diamo questi esempi al neurone così com'è, risponde con numeri qualunque: 0,75, oppure −0,25. Ma che
cosa vuol dire una lampadina accesa «meno 0,25»? Noi vogliamo una risposta **fra 0 e 1**, da leggere come
«quanto sono sicuro che sia accesa»: 0,93 vuol dire «quasi certamente sì», 0,06 «quasi certamente no».

Per ottenerla, dopo la somma pesata si aggiunge un ultimo passaggio: una funzione che **schiaccia**
qualunque numero fra 0 e 1. Si chiama **sigmoide**.

![La sigmoide: schiaccia qualunque somma fra 0 e 1. Somme molto negative danno quasi 0, molto positive quasi 1, zero dà 0,5.](sigmoid.svg)

Una funzione messa all'uscita del neurone si chiama **funzione di attivazione**. Il neurone completo è:
somma pesata, più bias, poi attivazione.

## Il codice

```python
def sigmoid(total):
    total = max(-60.0, min(60.0, total))
    return 1 / (1 + math.exp(-total))

def neuron(weights, bias, inputs, activation=sigmoid):
    total = bias
    for w, x in zip(weights, inputs):
        total += w * x
    return activation(total) if activation else total
```

`sigmoid` è la curva del disegno: la formula non serve ricordarla, basta sapere cosa fa (la prima riga
taglia i numeri enormi, dove la risposta è comunque 0 o 1). `neuron` è quello della lezione 08, con
un'ultima riga in più: il totale passa dall'attivazione prima di uscire.

## Proviamo

**Passo 1.** Prima **senza** attivazione, per vedere il problema.

```
python3 lessons/09-activation/lesson.py --circuit series --activation none
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
due interruttori in serie, attivazione: nessuna
  interruttori   lampadina   il neurone dice
  0  0           0            -0.25
  0  1           0             0.25
  1  0           0             0.25
  1  1           1             0.75
  w = [0.50, 0.50]   b = -0.25   loss = 0.0625
```

Con gli interruttori aperti dice −0,25; con tutti e due chiusi, 0,75. Ha fatto del suo meglio con una somma,
ma le risposte non si leggono come un sì o un no, e una esce perfino dall'intervallo fra 0 e 1.
</details>

**Passo 2.** Ora **con** la sigmoide.

```
python3 lessons/09-activation/lesson.py --circuit series --activation sigmoid
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
due interruttori in serie, attivazione: sigmoide
  interruttori   lampadina   il neurone dice
  0  0           0             0.00
  0  1           0             0.06
  1  0           0             0.06
  1  1           1             0.93
  w = [5.48, 5.48]   b = -8.31   loss = 0.0026
```

Adesso le risposte sono chiare: 0,00 – 0,06 – 0,06 per le tre combinazioni spente, **0,93** per l'unica
accesa. Guarda i pesi: ogni interruttore vale circa 5,5, e il bias è −8,3. Un interruttore solo (5,5 − 8,3)
dà una somma negativa: spento. Tutti e due (11 − 8,3) la rendono positiva: acceso. Il neurone ha imparato
che **servono tutti e due**.
</details>

**Passo 3.** Stesso neurone, altro circuito: due interruttori **in parallelo**. Basta chiuderne uno.

```
python3 lessons/09-activation/lesson.py --circuit parallel --activation sigmoid
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
due interruttori in parallelo, attivazione: sigmoide
  interruttori   lampadina   il neurone dice
  0  0           0             0.06
  0  1           1             0.97
  1  0           1             0.97
  1  1           1             1.00
  w = [6.18, 6.18]   b = -2.84   loss = 0.0013
```

Impara anche questo. I pesi sono simili a prima, ma il bias è molto meno negativo (−2,8): adesso un
interruttore solo basta a rendere la somma positiva. **Lo stesso identico neurone**, con pesi diversi, fa
due circuiti diversi. Che cosa fa un neurone sta tutto nei suoi pesi.
</details>

## Cosa hai visto

- Per rispondere sì o no, il neurone ha bisogno di una funzione che porti la sua somma fra 0 e 1.
- La risposta si legge come «quanto sono sicuro».
- Cambiando gli esempi, lo stesso neurone impara regole diverse.

## Le parole nuove

- **Funzione di attivazione**: la funzione che un neurone applica alla sua somma prima di rispondere.
- **Sigmoide**: un'attivazione che schiaccia tutto fra 0 e 1. Ne esistono altre (ne incontreremo una più
  avanti); l'idea è sempre questa.
- **Classificazione**: rispondere con una categoria (sì/no, gatto/cane) invece che con una quantità.

## Fatto quando…

Sai dire, guardando pesi e bias del passo 2, perché un interruttore solo non accende la lampadina.

## Fine del capitolo Mattone

Hai il mattone: un neurone con i suoi pesi, il bias e l'attivazione, che impara dagli esempi. Nel
prossimo capitolo, **Muro**, scoprirai che un mattone solo certe cose non le può fare, e che la soluzione
è metterne insieme più d'uno.

← [Lezione 08](../08-neuron/README.md) · → [Lezione 10 · Un neurone non basta](../10-layers/README.md)
