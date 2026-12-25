# Lezione 00 · Cosa stiamo per costruire

Capitolo **Prima di cominciare** · [🎬 video](../../video/00-rule-by-hand.mp4) · [il codice](lesson.py)

## Dove siamo

All'inizio. Non serve sapere niente di intelligenza artificiale, di matematica o di programmazione: quello
che serve lo costruiamo qui, un pezzo alla volta. In questa lezione non c'è ancora nessun «modello»: c'è solo
un programma normalissimo, per capire **che cosa cambia** quando al suo posto ne mettiamo uno che impara.

## L'idea

Un programma normale funziona così: una persona conosce la **regola** e la scrive. Per esempio: «un mio passo
è lungo 75 centimetri, quindi 4000 passi sono 3 chilometri». Il computer si limita a fare il conto.

Ma tante regole **nessuno le sa scrivere**. Qual è la regola per riconoscere un gatto in una foto? Per
continuare una frase in italiano? Nessuno riesce a scriverla riga per riga.

Allora si rovescia il gioco. Invece di dare al computer la regola, gli si danno **tanti esempi con la
risposta giusta** («questa foto è un gatto», «questa no») e si lascia che la regola la trovi lui.

![A sinistra un programma: regola e dati entrano, escono le risposte. A destra un modello: dati e risposte entrano, esce la regola.](program-vs-model.svg)

Quella regola trovata dagli esempi si chiama **modello**. Il lavoro di trovarla si chiama **addestramento**.
ChatGPT, Claude e gli altri sono questo: modelli enormi, addestrati su una quantità enorme di esempi.

Noi partiamo dal modello più piccolo che esista: la regola del passo qui sopra, ma **senza che nessuno ci dica
quanto è lungo il passo**. Lo troverà il computer da quattro camminate. Poi, un pezzo alla volta, arriveremo a
un modello che scrive.

## Come si usa questa pagina

- Ogni lezione ha dei **passi numerati**. Ogni passo ha un riquadro col bordo arancione: dentro c'è un
  comando e il pulsante **▶ Esegui**. Premilo e sotto compare la risposta del computer.
- Nella casella accanto al comando ci sono i **valori** da provare, per esempio `--steps 4000`. Puoi
  cambiare il numero e premere di nuovo Esegui, quante volte vuoi. Non si rompe niente.
- Sotto ogni passo c'è un riquadro chiuso, **«Cosa dovresti vedere»**. Prima prova tu, poi aprilo per
  confrontare e leggere la spiegazione.
- In alto a destra c'è scritto se **Python** è pronto. Python è il linguaggio in cui è scritto tutto: gira
  dentro questa pagina, non devi installare niente.
- Se preferisci guardare, in cima a ogni lezione c'è il **video** con gli stessi passi.

## Il codice

Puoi anche non leggerlo. Ma è corto, e tutto quello che c'è da capire sta in due righe:

```python
STRIDE = 0.75  # metri per passo: qualcuno l'ha misurato e l'ha scritto qui

def kilometres(steps):
    return steps * STRIDE / 1000
```

`STRIDE` è la lunghezza del passo. `kilometres` è la regola: i passi, per la lunghezza del passo, diviso mille
per passare da metri a chilometri. **Il numero 0.75 l'ha scritto una persona.** Tienilo d'occhio: è il
numero che dalla prossima lezione nessuno scriverà più.

## Proviamo

**Passo 1.** Premi Esegui: il programma calcola quanti chilometri sono 4000 passi.

```
python3 lessons/00-rule-by-hand/lesson.py --steps 4000
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
4000 passi sono 3.00 km
(regola scritta a mano: un passo = 0.75 metri)
```

Quattromila passi da 75 centimetri: tre chilometri. Il computer ha solo fatto una moltiplicazione, con la
regola che gli abbiamo dato noi.
</details>

**Passo 2.** Cambia il numero nella casella (per esempio 10000) e premi di nuovo Esegui.

```
python3 lessons/00-rule-by-hand/lesson.py --steps 10000
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
10000 passi sono 7.50 km
(regola scritta a mano: un passo = 0.75 metri)
```

La regola è sempre la stessa, cambia solo il dato in ingresso. Questo è un programma normale: non impara
niente, esegue.
</details>

**Passo 3.** Adesso la domanda che cambia tutto: e se **non sapessimo** che il passo è 75 centimetri?
Avremmo solo delle camminate già fatte, con passi e chilometri misurati. Guardale.

```
python3 lessons/00-rule-by-hand/lesson.py --examples
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
Quattro camminate misurate (nessuno ci ha detto quanto è lungo il passo):
  2000 passi  ->  1.5 km
  4000 passi  ->  3.1 km
  6000 passi  ->  4.4 km
  8000 passi  ->  6.1 km
```

Questi sono **esempi**: per ognuno conosciamo l'ingresso (i passi) e la risposta giusta (i chilometri). Guarda
bene: non sono perfetti. 2000 passi fanno 1,5 km, ma 4000 non fanno 3,0: fanno 3,1. Nella vita vera i passi
non sono tutti uguali. Dalla prossima lezione il computer dovrà tirare fuori la regola da qui.
</details>

## Cosa hai visto

- Un programma normale: la regola la scrive una persona, il computer la esegue.
- Un modello: la regola la trova il computer, partendo da esempi con la risposta giusta.
- Gli esempi veri non sono mai perfetti, e va bene così.

## Le parole nuove

- **Modello**: una regola trovata dal computer a partire da esempi, invece che scritta da una persona.
- **Addestramento** (in inglese *training*): il lavoro di trovare quella regola.
- **Esempi**, o **dati**: i casi di cui si conosce già la risposta giusta.

## Fatto quando…

Sai dire con parole tue la differenza fra «scrivere la regola» e «farla trovare dagli esempi».

→ [Lezione 01 · Una regola con un buco](../01-one-weight/README.md)
