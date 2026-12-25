# Lezione 12 · La colpa torna indietro

Capitolo **Muro** · [🎬 video](../../video/12-blame.mp4) · [il codice](lesson.py)

## Dove siamo

La rete della lezione 11 ha imparato da sola. Ma per trovare le pendenze abbiamo usato il metodo «a
tentativi»: per **ogni** peso lo si sposta di un pelo di qua, di un pelo di là, e ogni volta si ricalcola
tutto. Con nove pesi si può. Un modello vero ne ha miliardi: per **una sola mossa** servirebbero miliardi di
ricalcoli completi. Così non si addestrerebbe mai niente.

Serve un modo per avere tutte le pendenze **con un calcolo solo**. Lo costruiamo in due lezioni: qui su un
neurone solo, nella prossima sulla rete.

## L'idea

Torniamo al neurone della lezione 09 (interruttori in serie). Quando sbaglia, facciamoci una domanda da
officina: **di chi è la colpa?** Di quale peso, e quanta?

Si può rispondere ragionando all'indietro, dall'errore verso i pesi, in tre passaggi:

1. **Quanto ha sbagliato la risposta.** Se il neurone dice 0,6 e doveva dire 0, la risposta è troppo alta
   di 0,6. Questa è la colpa di partenza.
2. **Indietro attraverso la sigmoide.** La sigmoide è piatta agli estremi e ripida al centro (guarda la
   curva della lezione 09). Se il neurone è già molto sicuro (vicino a 0 o a 1), toccare la somma cambia
   poco la risposta: la colpa che passa è piccola. Se è incerto (vicino a 0,5), ne passa tanta. In numeri,
   la colpa si moltiplica per `risposta × (1 − risposta)`.
3. **Divisa fra i pesi.** Ogni peso moltiplica il suo ingresso. Se l'ingresso era 0 (interruttore aperto),
   quel peso non ha contribuito per niente: colpa zero. Se era 1, si prende la colpa intera. In numeri: la
   colpa di ogni peso è `colpa × il suo ingresso`. Il bias non moltiplica niente, quindi la prende sempre
   tutta.

Il numero che ne esce per ogni peso **è la sua pendenza**: la stessa che trovavamo a tentativi, ottenuta
calcolando il neurone **una volta sola**.

Non serve fidarsi: in questa lezione calcoliamo le pendenze in tutti e due i modi e le mettiamo una accanto
all'altra.

## Il codice

```python
def slopes_by_formula(weights, bias):
    slope_w, slope_b = [0.0, 0.0], 0.0
    for inputs, truth in SERIES:
        answer = neuron(weights, bias, inputs)
        blame = 2 * (answer - truth) / len(SERIES)   # 1. di quanto sbaglia questa risposta
        blame = blame * answer * (1 - answer)        # 2. indietro attraverso la sigmoide
        slope_w[0] += blame * inputs[0]              # 3. a ogni peso una parte
        slope_w[1] += blame * inputs[1]              #    grande quanto il suo ingresso
        slope_b += blame                             #    (al bias sempre tutta)
    return slope_w, slope_b
```

Le tre righe numerate sono i tre passaggi di sopra. `blame` è la colpa. Il `2` e la divisione per il numero
di esempi vengono dalla ricetta della loss (il quadrato e la media): sono solo il modo di tenere i conti
allineati con quelli della lezione 02.

## Proviamo

**Passo 1.** Le pendenze nei due modi, sugli stessi pesi.

```
python3 lessons/12-blame/lesson.py --check
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
pendenze con i pesi w = [0.5, -0.3], b = 0.1
              a tentativi   con la formula
  peso 1        +0.021842        +0.021842
  peso 2        +0.003696        +0.003696
  bias          +0.143013        +0.143013
  calcoli del neurone: 24 a tentativi, 4 con la formula
```

**Uguali**, fino alla sesta cifra. Ma guarda l'ultima riga: a tentativi il neurone è stato calcolato 24
volte, con la formula 4 (una per esempio). Stesso risultato, un sesto del lavoro.
</details>

**Passo 2.** Addestriamo il neurone usando la formula.

```
python3 lessons/12-blame/lesson.py --method formula
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
due interruttori in serie, pendenze con la formula, 2000 mosse
  interruttori   lampadina   il neurone dice
  0  0           0             0.00
  0  1           0             0.06
  1  0           0             0.06
  1  1           1             0.93
  w = [5.48, 5.48]   b = -8.31
  calcoli del neurone durante l'addestramento: 8000
```

Gli stessi pesi della lezione 09 (5,48 – 5,48 – −8,31) e le stesse risposte. In tutto 8000 calcoli del
neurone.
</details>

**Passo 3.** E lo stesso addestramento col metodo vecchio.

```
python3 lessons/12-blame/lesson.py --method nudge
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
due interruttori in serie, pendenze a tentativi, 2000 mosse
  interruttori   lampadina   il neurone dice
  0  0           0             0.00
  0  1           0             0.06
  1  0           0             0.06
  1  1           1             0.93
  w = [5.48, 5.48]   b = -8.31
  calcoli del neurone durante l'addestramento: 48000
```

Identico risultato, ma 48000 calcoli: sei volte tanto. E qui i parametri sono tre. Il costo del metodo a
tentativi cresce con il numero dei pesi; quello della formula no.
</details>

## Cosa hai visto

- La pendenza di ogni peso si può calcolare ragionando all'indietro dall'errore, invece che a tentativi.
- I due modi danno gli stessi numeri: uno si usa per lavorare, l'altro per controllare.
- La formula costa un solo calcolo del neurone per esempio, quanti che siano i pesi.

## Le parole nuove

- **Derivata**: il nome che la matematica dà alla pendenza calcolata con una formula invece che a tentativi.
  È la stessa cosa che usi dalla lezione 04.
- **Regola della catena** (*chain rule*): il principio usato qui. Se l'errore passa attraverso più passaggi
  uno dopo l'altro (pesi → somma → sigmoide → risposta), la colpa si ottiene **moltiplicando** l'effetto di
  ogni passaggio, andando all'indietro.

## Fatto quando…

Hai visto le due colonne del passo 1 coincidere, e sai dire perché un peso con l'ingresso a 0 non riceve
colpa.

← [Lezione 11](../11-learning-layers/README.md) · → [Lezione 13 · La backpropagation](../13-backprop/README.md)
