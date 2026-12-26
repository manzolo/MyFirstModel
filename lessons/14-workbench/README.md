# Lezione 14 · Rimonta tu i pezzi

Capitolo **Muro** · [🎬 video](../../video/14-workbench.mp4) · [il codice](lesson.py)

## Dove siamo

Hai visto costruire un modello che impara, un pezzo alla volta. Guardare però non è come montare. Questa lezione
non insegna niente di nuovo: è un **banco di lavoro**. Ti do un addestramento con quattro buchi e tu ci metti i pezzi
giusti. Se ne sbagli uno, lo vedi subito da come si comporta.

## L'idea

Ogni addestramento di questo corso, dal peso solo alla rete, è fatto di quattro pezzi in cerchio:

1. **il modello** dà una risposta;
2. **la loss** dice quanto è sbagliata;
3. **la pendenza** dice da che parte spostare ogni peso;
4. **la mossa** lo sposta un poco.

E si ricomincia dal primo. Il problema è quello della pizzeria (lezione 07): dagli scontrini bisogna ritrovare 7 euro a
pizza e 3 di consegna. Per ogni buco hai **tre pezzi** fra cui scegliere, e uno solo va bene.

## Il codice

La scelta si scrive con quattro cifre, una per buco. Per esempio `1233` vuol dire: pezzo 1 per il modello, pezzo 2 per la
loss, pezzo 3 per la pendenza, pezzo 3 per la mossa. Il programma monta quei pezzi e fa **davvero** 300 mosse di addestramento: non ti
dà un voto, ti fa vedere cosa succede.

```python
for _ in range(MOVES):
    slope_w = slope_of(loss(w + nudge, b), loss(w - nudge, b), nudge)
    slope_b = slope_of(loss(w, b + nudge), loss(w, b - nudge), nudge)
    w, b = move(w, slope_w), move(b, slope_b)
```

## Proviamo

**Passo 1.** Guarda i pezzi sul banco.

```
python3 lessons/14-workbench/lesson.py --show
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
buco 1: il modello
   1)  w + x + b
   2)  w * x + b
   3)  w * x
buco 2: la loss
   1)  media degli sbagli al quadrato
   2)  somma degli sbagli, col loro segno
   3)  lo sbaglio del primo esempio soltanto
buco 3: la pendenza
   1)  loss un pelo a destra
   2)  (loss a destra + loss a sinistra) / 2 peli
   3)  (loss a destra - loss a sinistra) / 2 peli
buco 4: la mossa
   1)  peso - learning rate x pendenza
   2)  peso + learning rate x pendenza
   3)  peso - learning rate
```

Prima di andare avanti, scegline uno per buco e scrivi le quattro cifre da qualche parte.
</details>

**Passo 2.** Monta. Parti da 1111: alcuni pezzi sono giusti, altri no. Confrontala con le quattro cifre che hai scritto, e correggi
un buco alla volta finché non leggi «funziona!». Prima di premere, prova a dire **cosa** stai correggendo: il conto della pizzeria,
il voto, la pendenza o il verso della mossa. Una correzione giusta può non bastare a vedere un miglioramento: finché resta un altro
pezzo sbagliato, può esplodere lo stesso.

```
python3 lessons/14-workbench/lesson.py --choices 1111
```

<details><summary>Un aiuto per ogni buco (non la soluzione)</summary>

- Il modello: pensa al conto della pizzeria. Tre pizze costano tre volte una pizza, più la consegna.
- La loss: uno sbaglio di +2 e uno di −2 non devono cancellarsi, e contano tutti gli esempi.
- La pendenza: è una **differenza** fra due loss, divisa per quanto ti sei spostato.
- La mossa: si va **contro** la pendenza, e il passo è più lungo dove è più ripido.
</details>

**Passo 3.** Ora che funziona, rompilo apposta: cambia solo l'ultima cifra in 2.

```
python3 lessons/14-workbench/lesson.py --choices 2132
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
  buco 1, il modello: w * x + b
  buco 2, la loss: media degli sbagli al quadrato
  buco 3, la pendenza: (loss a destra - loss a sinistra) / 2 peli
  buco 4, la mossa: peso + learning rate x pendenza
l'addestramento è esploso: i pesi sono diventati enormi
```

Un segno sbagliato, e il peso corre **in salita** invece che in discesa. È uno degli errori più comuni di chi scrive un
addestramento a mano, e adesso lo sai riconoscere.
</details>

**Passo 4.** Un guasto più subdolo: un modello senza bias.

```
python3 lessons/14-workbench/lesson.py --choices 3131
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
  buco 1, il modello: w * x
  buco 2, la loss: media degli sbagli al quadrato
  buco 3, la pendenza: (loss a destra - loss a sinistra) / 2 peli
  buco 4, la mossa: peso - learning rate x pendenza
  pizze   pagato   il modello dice
      1    10.00              7.85
      2    17.00             15.69
      3    24.00             23.54
      5    38.00             39.23
non ha imparato: sbaglia fino a 2.15 euro
```

Questo non esplode: gira tranquillo e sbaglia di un paio d'euro. L'addestramento è giusto, è il **modello** che non può
rappresentare la consegna. I guasti che non danno nell'occhio sono i più difficili da trovare.
</details>

<details><summary>La soluzione del passo 2</summary>

2131: `w * x + b`, la media degli sbagli al quadrato, la differenza fra le due loss, peso meno learning rate per
pendenza.
</details>

## Cosa hai visto

- Un addestramento è un cerchio di quattro pezzi: modello, loss, pendenza, mossa.
- Ogni pezzo sbagliato lascia una traccia diversa: esplode, sta fermo, oppure impara male.
- La stessa struttura regge un peso solo e un modello con miliardi di parametri.

## Le parole nuove

Nessuna: qui si usano quelle che hai già.

## Fatto quando…

Hai letto «funziona!» e sai dire a parole cosa fa ognuno dei quattro pezzi.

## Fine del capitolo Muro

Fermati un momento a guardare cosa hai in mano. Un **modello** fatto di **neuroni** in **strati**, coi suoi **pesi** partiti a
caso. Una **loss** che dice quanto sbaglia. La **backpropagation** che trova il **gradiente**. La **discesa del gradiente** che
corregge i pesi, col suo **learning rate**. Sono parole che sentivi dire, e adesso le hai montate con le tue mani.

Un modello che scrive è fatto di questi stessi pezzi: molti di più, e disposti in un modo particolare.

← [Lezione 13](../13-backprop/README.md) · → [In casa, con PyTorch 1 · L'officina](../../pytorch/01-setup/README.md)
