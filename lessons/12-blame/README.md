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

Torniamo al neurone della lezione 09 (interruttori in serie). La domanda è sempre quella della lezione 04, una per ogni peso: **«se lo
aumento di un pelo, di quanto cambia la loss?»** Finora per rispondere si provava. Adesso ci arriviamo con un conto.

Un peso però non tocca la loss direttamente. Cambia la **somma**, la somma cambia la **risposta**, e la risposta cambia la **loss**:

```
peso → somma → risposta → loss
```

È una fila di ingranaggi. Se il primo fa girare il secondo al doppio, e il secondo fa girare il terzo al triplo, dal primo al
terzo è 2 × 3 = 6 volte. Quindi: si trova quanto conta ogni ingranaggio, e **si moltiplica**. Si parte dal fondo, dalla loss, e si
cammina **all'indietro**.

Facciamolo con un esempio vero: il primo interruttore è chiuso (1), il secondo aperto (0), quindi la lampadina è spenta e la
risposta giusta è 0. Il neurone, coi pesi ancora sbagliati, risponde 0,6457.

**Tappa 1: dalla loss alla risposta.** La loss è il quadrato dello sbaglio, e per il quadrato c'è una regola comodissima: **la
pendenza del quadrato è il doppio del numero**. Provala: 0,60 al quadrato fa 0,3600; 0,61 al quadrato fa 0,3721. Il numero è salito
di 0,01, il quadrato di circa 0,012: circa 1,2 volte tanto, cioè il doppio di 0,60. Poi si divide per 4, perché la loss è la media
di quattro esempi. Qui: `2 × 0,6457 ÷ 4 ≈ 0,3228`.

**Tappa 2: attraverso la sigmoide.** La sigmoide è ripida al centro e piatta agli estremi (guarda la curva della lezione 09). Anche
qui c'è una regola pronta: la sua pendenza è `risposta × (1 − risposta)`. Qui: `0,6457 × 0,3543 ≈ 0,2288`. È il secondo ingranaggio, quindi
si moltiplica: `0,3228 × 0,2288 ≈ 0,0739`.

**Tappa 3: dalla somma ai pesi.** Ogni peso entra nella somma moltiplicato per il suo ingresso, quindi l'ultimo ingranaggio **è
l'ingresso**. Il primo interruttore vale 1: `0,0739 × 1 = 0,0739`. Il secondo vale 0: `0,0739 × 0 = 0`. Il suo peso in questo esempio non
conta niente: anche se lo cambi, la somma resta uguale. Il bias entra nella somma così com'è: 0,0739.

Ecco le tre pendenze per questo esempio, arrotondate: 0,07 – 0 – 0,07. Si fa lo stesso per gli altri tre esempi, si sommano, e si hanno le
pendenze vere: le stesse che trovavamo a tentativi, ma calcolando il neurone una volta sola per esempio.

Il numero che torna indietro lo chiameremo **colpa**, ma è solo un soprannome: dice quanto cambierebbe la loss se quel pezzo
aumentasse di un pelo. Non è una torta da dividere in fette: il primo peso e il bias prendono 0,07 **tutti e due**. E ha un segno, come ogni pendenza: più vuol dire «questo peso
deve calare», meno «deve crescere».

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

Le righe numerate sono le tre tappe di sopra. `blame` («colpa») è il numero che cammina all'indietro.

## Proviamo

**Passo 1.** Un esempio solo, tappa per tappa, coi numeri veri.

```
python3 lessons/12-blame/lesson.py --one
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
esempio: interruttori 1 e 0, la risposta giusta è 0
pesi: w = [0.5, -0.3], b = 0.1
andata
  somma    = 0.5 x 1 + (-0.3) x 0 + 0.1 = 0.6000
  risposta = sigmoide(0.6000) = 0.6457
ritorno
  tappa 1, dalla loss:     2 x (0.6457 - 0) / 4 = 0.3228
  tappa 2, la sigmoide:    0.3228 x 0.6457 x (1 - 0.6457) = 0.0739
  tappa 3, al peso 1:      0.0739 x 1 = 0.0739
           al peso 2:      0.0739 x 0 = 0.0000
           al bias:        0.0739
```

All'andata si calcola la risposta: 0,65 invece di 0. Al ritorno la colpa parte da 0,32 e attraversando la sigmoide diventa 0,07.
Arriva intera sia al peso 1 sia al bias. Al peso 2 arriva **zero**, perché il suo interruttore era aperto.
</details>

**Passo 2.** Lo stesso per tutti e quattro gli esempi, sommati. A sinistra le pendenze trovate a tentativi, a
destra quelle della formula.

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

Coincidono in tutte le cifre stampate. Ma guarda l'ultima riga: a tentativi il neurone è stato calcolato 24 volte,
con la formula 4, una per esempio.
</details>

**Passo 3.** Addestriamo il neurone usando la formula.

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

Gli stessi pesi della lezione 09 (5,48 – 5,48 – −8,31) e le stesse risposte, calcolando il neurone 8000 volte.
</details>

**Passo 4.** E lo stesso addestramento a tentativi.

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

Stesso risultato, ma 48000 calcoli: sei volte tanto. E qui i parametri sono solo tre: a tentativi servono due
ricalcoli **per ogni parametro**, e più parametri ci sono più il divario cresce.
</details>

## Cosa hai visto

- La pendenza di ogni peso si può calcolare camminando all'indietro dall'errore, invece che a tentativi.
- I due modi danno gli stessi numeri: uno si usa per lavorare, l'altro per controllare.
- La formula non deve ricalcolare tutto due volte per ogni peso: basta un'andata e un ritorno per esempio.

## Le parole nuove

- **Derivata**: il nome matematico della pendenza in un punto preciso. Spostare il peso di un pelo ne dà una stima
  ottima; le formule di questa lezione la danno esatta.
- **Regola della catena** (*chain rule*): il principio usato qui. Se l'errore attraversa più tappe una dopo l'altra
  (peso → somma → sigmoide → risposta → loss), la pendenza totale è il **prodotto** delle pendenze di ogni tappa.

## Fatto quando…

Guardando il passo 1, sai dire perché il peso 2 riceve colpa zero.

← [Lezione 11](../11-learning-layers/README.md) · → [Lezione 13 · La backpropagation](../13-backprop/README.md)
