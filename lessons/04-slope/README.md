# Lezione 04 · La pendenza

Capitolo **Argilla** · [🎬 video](../../video/04-slope.mp4) · [il codice](lesson.py)

## Dove siamo

Sappiamo che la loss è una valle e che il peso migliore sta sul fondo (lezione 03). Sappiamo anche che
guardare tutta la valle è impossibile quando i pesi sono tanti. Ci serve un modo per scendere **senza
vederla**.

## L'idea

Immagina di essere in montagna, di notte, nella nebbia. Il fondovalle non lo vedi. Ma una cosa la senti
benissimo, coi piedi: **da che parte il terreno scende**, e quanto è ripido. E ti basta: fai un passo in
discesa, risenti, un altro passo.

Coi numeri si fa uguale. Da un peso qualunque:

1. sposto il peso **di un pelo a sinistra** e calcolo la loss;
2. lo sposto **di un pelo a destra** e calcolo la loss;
3. confronto le due.

Se a destra la loss è più bassa, il terreno scende verso destra: il peso deve **crescere**. Se è più bassa a
sinistra, deve **calare**. Se sono uguali, sono sul fondo.

![La loss per ogni peso disegna una valle. Due frecce mostrano da che parte scende il terreno.](slope.svg)

Attento a non confondere due numeri diversi. Se cambi l'uno cambia anche l'altro, ma non sempre nello stesso verso. Il **peso** è la manopola, e nel disegno cresce
andando a destra; la **loss** è il voto, e nel disegno cala andando in basso. Quello che vogliamo far calare è la loss.

La **pendenza** è un numero che risponde sempre alla stessa domanda: **«se aumento il peso di un pelo, la loss sale o scende?»**

- Segno **meno**: la loss **scende**. È quello che vogliamo, quindi il peso va **aumentato**.
- Segno **più**: la loss **sale**. È il verso sbagliato, quindi il peso va **diminuito**.

Il segno meno, quindi, **non** vuol dire «diminuisci il peso». Parla della loss, non del peso. Il peso va sempre dalla parte
**opposta** al segno.

La grandezza, senza guardare il segno, dice quanto è ripido: −15 è più ripido di −3, e vicino a zero è quasi piatto.

In una valle semplice come la nostra, ripido vuol dire anche «lontano dal fondo» e piatto «quasi arrivato».
Ma attento: la pendenza racconta solo il terreno **sotto i piedi**. Nelle reti più complicate, che vedremo
nel capitolo Muro, si può trovare un tratto piatto anche lontano dal punto migliore.

## Il codice

```python
NUDGE = 0.001  # «un pelo»: di quanto sposto il peso per sentire il terreno

def slope(weight):
    return (loss(weight + NUDGE) - loss(weight - NUDGE)) / (2 * NUDGE)
```

La loss un pelo a destra, meno la loss un pelo a sinistra: se a destra è più bassa, viene un numero negativo. Poi si divide per la distanza fra i due punti (due peli).
Per sapere da che parte andare bastano **due** calcoli della loss, non sedici.

## Proviamo

**Passo 1.** La pendenza sotto il peso 0,5.

```
python3 lessons/04-slope/lesson.py --weight 0.5
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
peso = 0.5   loss = 1.9575
  un pelo a sinistra (peso 0.499): loss = 1.9728
  un pelo a destra   (peso 0.501): loss = 1.9422
  pendenza = -15.300
  se il peso aumenta, la loss scende: il peso deve crescere
```

Guarda i due numeri separatamente. Il peso passa da 0,499 a 0,501: **aumenta**. La loss passa da 1,9728 a 1,9422: **scende**.
Per questo la pendenza ha il segno meno, e per questo il peso deve crescere: il fondo è dalla parte dei pesi più grandi.
</details>

**Passo 2.** Scommetti prima di premere: sotto il peso 1,0 la pendenza avrà il segno più o il segno meno?

```
python3 lessons/04-slope/lesson.py --weight 1.0
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
peso = 1.0   loss = 1.8075
  un pelo a sinistra (peso 0.999): loss = 1.7928
  un pelo a destra   (peso 1.001): loss = 1.8222
  pendenza = +14.700
  se il peso aumenta, la loss sale: il peso deve calare
```

Segno più: se il peso aumenta, la loss sale. Siamo sull'altro versante, e per far scendere la loss il peso deve calare.
</details>

**Passo 3.** Avviciniamoci al fondo: 0,7.

```
python3 lessons/04-slope/lesson.py --weight 0.7
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
peso = 0.7   loss = 0.0975
  un pelo a sinistra (peso 0.699): loss = 0.1008
  un pelo a destra   (peso 0.701): loss = 0.0942
  pendenza = -3.300
  se il peso aumenta, la loss scende: il peso deve crescere
```

Ancora segno meno, quindi il peso deve ancora crescere. Ma il terreno è molto meno ripido: −3,3 invece di −15,3. **Più sei
vicino al fondo, più la pendenza si avvicina a zero.** Tienilo a mente: nella prossima lezione fa quasi tutto il lavoro.
</details>

**Passo 4.** E proprio sul fondo, a 0,755?

```
python3 lessons/04-slope/lesson.py --weight 0.755
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
peso = 0.755   loss = 0.0067
  un pelo a sinistra (peso 0.754): loss = 0.0068
  un pelo a destra   (peso 0.756): loss = 0.0068
  pendenza = +0.000
  è piatto: sei sul fondo della valle
```

Piatto: a destra e a sinistra la loss è uguale. In questa valle vuol dire che siamo arrivati.
</details>

## Cosa hai visto

- Da un peso qualunque si può sapere da che parte sta il fondo, senza vedere la valle.
- Il segno della pendenza dice cosa fa la **loss** se il peso aumenta. Il peso va dalla parte opposta al segno.
- La grandezza dice quanto è ripido lì dove sei.
- Sul fondo la pendenza è zero.

## Le parole nuove

- **Pendenza**: quanto cambia la loss, diviso quanto ho spostato il peso. Dice quanto è ripido il terreno in quel
  punto, e verso dove.
- **Gradiente**: il nome che si usa quando i pesi sono tanti. È l'elenco delle pendenze, una per ogni peso:
  a ognuno dice «tu cresci» o «tu cala», e di quanto conta. Con un peso solo, gradiente e pendenza sono la
  stessa cosa.

## Fatto quando…

Sai rispondere a questa: al peso 1,2 la pendenza è +26,7. Il peso va aumentato o diminuito, e cosa farà la loss?

<details><summary>La risposta</summary>

Va **diminuito**. Il segno più dice che aumentando il peso la loss sale: allora si va dall'altra parte, e la loss scende.
</details>

← [Lezione 03](../03-valley/README.md) · → [Lezione 05 · L'addestramento](../05-training/README.md)
