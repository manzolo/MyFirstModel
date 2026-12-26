# Lezione 02 · Quanto sbaglia? Un voto al peso

Capitolo **Argilla** · [🎬 video](../../video/02-loss.mp4) · [il codice](lesson.py)

## Dove siamo

Nella lezione 01 hai cercato il peso giusto a occhio, confrontando strisce. Funziona finché i pesi sono
vicini; poi non si capisce più quale sia meglio. E soprattutto: un computer non ha occhi. Per far lavorare lui
ci serve **un numero solo** che dica quanto il modello sta sbagliando.

## L'idea

Costruiamo quel numero in tre mosse.

**Uno: lo sbaglio di ogni camminata.** Quello che dice il modello, meno la verità. Se il modello dice 1,0 km
e la camminata era di 1,5, lo sbaglio è −0,5.

**Due: lo eleviamo al quadrato**, cioè lo moltiplichiamo per sé stesso. −0,5 × −0,5 fa 0,25. Perché? Per
due ragioni:

- il quadrato non è mai negativo. Se sommassimo gli sbagli così come sono, uno sbaglio di −0,5 e uno di +0,5
  darebbero zero, e un modello che sbaglia sempre sembrerebbe perfetto;
- uno sbaglio grosso pesa molto più di tanti piccoli: sbagliare di 2 costa 4, sbagliare di 0,5 costa 0,25.

**Tre: facciamo la media** dei quattro quadrati, così il numero non dipende da quante camminate abbiamo.

Quel numero finale si chiama **loss** (in italiano «perdita»). È il voto del peso, ma al contrario della
scuola: **più è basso, meglio è**. Zero vorrebbe dire nessuno sbaglio.

## Il codice

Al file della lezione 01 si aggiunge questo:

```python
def loss(weight, data=WALKS):
    total = 0.0
    for steps, km in data:
        mistake = predict(weight, steps) - km
        total += mistake * mistake
    return total / len(data)
```

Per ogni camminata: calcolo lo sbaglio (`mistake`), lo moltiplico per sé stesso e lo aggiungo al totale. Alla
fine divido per il numero di camminate. Sono le tre mosse di prima, una per riga.

## Proviamo

**Passo 1.** Il voto del peso 0,5, col conto fatto passo per passo.

```
python3 lessons/02-loss/lesson.py --weight 0.5
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
peso = 0.5
  passi (mila)   vero   modello   sbaglio   al quadrato
             2   1.50      1.00     -0.50        0.2500
             4   3.10      2.00     -1.10        1.2100
             6   4.40      3.00     -1.40        1.9600
             8   6.10      4.00     -2.10        4.4100
                            somma dei quadrati        7.8300
                            diviso 4 = la loss        1.9575
```

Leggi la tabella da sinistra: quanto era la camminata vera, cosa ha detto il modello, lo sbaglio, lo sbaglio
al quadrato. Sotto, la somma dei quattro quadrati e la loro media: **1,9575**. Questa è la loss del peso 0,5.
</details>

**Passo 2.** Ora il peso 0,8. Prima di premere, scommetti: la loss sarà più alta o più bassa di 1,9575?

```
python3 lessons/02-loss/lesson.py --weight 0.8
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
peso = 0.8
  passi (mila)   vero   modello   sbaglio   al quadrato
             2   1.50      1.60     +0.10        0.0100
             4   3.10      3.20     +0.10        0.0100
             6   4.40      4.80     +0.40        0.1600
             8   6.10      6.40     +0.30        0.0900
                            somma dei quadrati        0.2700
                            diviso 4 = la loss        0.0675
```

**0,0675**: quasi trenta volte più bassa. Adesso «0,8 è meglio di 0,5» non è più un'impressione: sono due
numeri che si confrontano.
</details>

**Passo 3.** Adesso puoi decidere quello che a occhio non riuscivi: meglio 0,7 o 0,8?

```
python3 lessons/02-loss/lesson.py --weight 0.7
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
peso = 0.7
  passi (mila)   vero   modello   sbaglio   al quadrato
             2   1.50      1.40     -0.10        0.0100
             4   3.10      2.80     -0.30        0.0900
             6   4.40      4.20     -0.20        0.0400
             8   6.10      5.60     -0.50        0.2500
                            somma dei quadrati        0.3900
                            diviso 4 = la loss        0.0975
```

0,0975 contro 0,0675: vince 0,8, di poco. Il peso migliore di tutti sta in mezzo.
</details>

**Passo 4.** Cerca tu il peso con la loss più bassa che riesci a trovare.

```
python3 lessons/02-loss/lesson.py --weight 0.75
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
peso = 0.75
  passi (mila)   vero   modello   sbaglio   al quadrato
             2   1.50      1.50     +0.00        0.0000
             4   3.10      3.00     -0.10        0.0100
             6   4.40      4.50     +0.10        0.0100
             8   6.10      6.00     -0.10        0.0100
                            somma dei quadrati        0.0300
                            diviso 4 = la loss        0.0075
```

Intorno a 0,75 la loss scende sotto 0,01. Ma non arriva a zero, qualunque peso provi: le quattro camminate non
sono perfette, e nessuna regola del tipo «peso × passi» può riprodurle tutte. Va bene così: cerchiamo il peso
che sbaglia **meno**, non quello che non sbaglia mai.
</details>

## Cosa hai visto

- Si può riassumere «quanto sbaglia il modello» in un numero solo.
- Con quel numero, due pesi si confrontano senza guardare niente: vince quello con la loss più bassa.
- Con queste quattro camminate e un peso solo, la loss non può arrivare a zero.

## Le parole nuove

- **Loss** (*perdita*): il numero che dice quanto sbaglia il modello sugli esempi. Quando si addestra un
  modello, quello che si guarda scendere sullo schermo è questo.
- **Errore quadratico medio**: la ricetta che abbiamo usato (sbaglio, quadrato, media). Ce ne sono altre; più
  avanti ne incontreremo una adatta alle parole.

## Fatto quando…

Hai trovato un peso con la loss sotto 0,01, e sai dire perché non può arrivare a zero.

← [Lezione 01](../01-one-weight/README.md) · → [Lezione 03 · La valle](../03-valley/README.md)
