# Lezione 01 · Una regola con un buco

Capitolo **Argilla** · [🎬 video](../../video/01-one-weight.mp4) · [il codice](lesson.py)

## Dove siamo

Nella lezione 00 la regola era scritta a mano: un passo = 0,75 metri. Adesso facciamo finta di non saperlo.
Abbiamo solo quattro camminate misurate, e vogliamo che la lunghezza del passo salti fuori da lì.

## L'idea

Prima una comodità: da qui in avanti contiamo i passi **a migliaia**. Scriviamo 4 per dire 4000 passi, così i
numeri restano piccoli e il risultato esce direttamente in chilometri.

Scriviamo la regola lasciando **un buco** al posto del numero che non conosciamo:

```
chilometri = ? × migliaia di passi
```

Quel punto interrogativo è un numero che possiamo girare come una manopola. Si chiama **peso**. La regola col
buco, tutta insieme, è il nostro **modello**: il più piccolo possibile, con un peso solo.

Per ora la manopola la giriamo **noi, a mano**: proviamo un numero e guardiamo se il modello ci azzecca. È
scomodo apposta. Nelle prossime lezioni costruiremo, un pezzo alla volta, il modo di farla girare al
computer.

Ecco le quattro camminate (i punti) e cosa dice il modello con due pesi diversi (le rette):

![Le quattro camminate come punti, e due rette: quella del peso 0,5 passa sotto i punti, quella del peso 0,8 appena sopra.](walks.svg)

Cambiare il peso vuol dire **inclinare la retta**. Un buon peso è quello la cui retta passa più vicino ai
punti. Nota che i punti non stanno tutti in fila: nessuna retta li prende tutti e quattro.

## Il codice

```python
WALKS = [(2, 1.5), (4, 3.1), (6, 4.4), (8, 6.1)]

def predict(weight, steps):
    return weight * steps
```

`WALKS` sono gli esempi: quattro coppie (migliaia di passi, chilometri). `predict` è il modello: prende il
peso e i passi, e risponde coi chilometri che secondo lui hai fatto. Tutto il resto del file serve a
stampare.

## Proviamo

**Passo 1.** Parti da un peso a caso: 0,5. Per ogni camminata vedrai due strisce: quella vera e quella che
dice il modello.

```
python3 lessons/01-one-weight/lesson.py --weight 0.5
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
peso = 0.5
  2 mila passi
    vero      1.50 km  ████████
    modello   1.00 km  █████   sbaglia di -0.50
  4 mila passi
    vero      3.10 km  ████████████████
    modello   2.00 km  ██████████   sbaglia di -1.10
  6 mila passi
    vero      4.40 km  ██████████████████████
    modello   3.00 km  ███████████████   sbaglia di -1.40
  8 mila passi
    vero      6.10 km  ██████████████████████████████
    modello   4.00 km  ████████████████████   sbaglia di -2.10
```

La striscia del modello è sempre **più corta** di quella vera: dice meno chilometri di quelli fatti. In fondo
a ogni riga c'è di quanto sbaglia: sempre col segno meno. Il peso è troppo piccolo.
</details>

**Passo 2.** Prova un peso più grande: 0,8.

```
python3 lessons/01-one-weight/lesson.py --weight 0.8
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
peso = 0.8
  2 mila passi
    vero      1.50 km  ████████
    modello   1.60 km  ████████   sbaglia di +0.10
  4 mila passi
    vero      3.10 km  ████████████████
    modello   3.20 km  ████████████████   sbaglia di +0.10
  6 mila passi
    vero      4.40 km  ██████████████████████
    modello   4.80 km  ████████████████████████   sbaglia di +0.40
  8 mila passi
    vero      6.10 km  ██████████████████████████████
    modello   6.40 km  ████████████████████████████████   sbaglia di +0.30
```

Molto meglio: le strisce sono quasi uguali. Ma adesso il modello sbaglia **per eccesso** (segno più): 0,8 è
un po' troppo.
</details>

**Passo 3.** Il peso giusto sta fra 0,5 e 0,8. Cercalo tu: cambia il numero nella casella e premi Esegui,
finché le strisce ti sembrano il più possibile uguali.

```
python3 lessons/01-one-weight/lesson.py --weight 0.7
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
peso = 0.7
  2 mila passi
    vero      1.50 km  ████████
    modello   1.40 km  ███████   sbaglia di -0.10
  4 mila passi
    vero      3.10 km  ████████████████
    modello   2.80 km  ██████████████   sbaglia di -0.30
  6 mila passi
    vero      4.40 km  ██████████████████████
    modello   4.20 km  █████████████████████   sbaglia di -0.20
  8 mila passi
    vero      6.10 km  ██████████████████████████████
    modello   5.60 km  ████████████████████████████   sbaglia di -0.50
```

Con 0,7 sbaglia di poco, per difetto. Provando ancora troverai che i pesi buoni stanno intorno a 0,75. Ma
ti sarai accorto di una cosa: decidere **a occhio** fra 0,74 e 0,76, guardando otto strisce, è difficile. Ci
serve un modo per dare un voto a un peso. È la prossima lezione.
</details>

## Cosa hai visto

- Un modello è una regola con dei numeri regolabili dentro. Il nostro ne ha uno.
- Cambiando il peso cambia la risposta del modello. Alcuni pesi sono migliori di altri.
- «Migliore» vuol dire: le risposte del modello sono più vicine a quelle vere degli esempi.

## Le parole nuove

- **Peso** (*weight*): un numero regolabile dentro il modello. Quando senti dire «i pesi di un modello», sono
  questi numeri: quello che il modello ha imparato sta tutto lì.
- **Parametro**: il nome generico di un numero regolabile. «Un modello da 7 miliardi di parametri» ha 7
  miliardi di manopole come questa. Il nostro ne ha una.

## Fatto quando…

Hai trovato a mano un peso con cui il modello sbaglia meno di mezzo chilometro su tutte e quattro le
camminate.

← [Lezione 00](../00-rule-by-hand/README.md) · → [Lezione 02 · Quanto sbaglia?](../02-loss/README.md)
