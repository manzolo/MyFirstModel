# In casa, con PyTorch 5 · Un modello che scrive

Capitolo **In casa, con PyTorch** · [🎬 video](../../video/pytorch-05-writer.mp4) · [il codice](lesson.py)

## Dove siamo

Hai tutto quello che serve: una rete, l'addestramento, l'esame, il file dei pesi. Con questi pezzi costruiamo l'oggetto per cui
siamo partiti: un modello che **scrive**.

## L'idea

Scrivere sembra lontanissimo dal riconoscere cifre. Invece è lo stesso mestiere, con una domanda sola:

```
date le ultime 16 lettere, qual è la prossima?
```

Se la rete sa rispondere, scrive: indovina una lettera, la aggiunge al testo, e si rifà la domanda. Una alla volta.

E gli esempi con la risposta giusta? Sono **gratis**: ogni pezzo di un libro ne è pieno. Dopo «C'era una vol» viene «t»: lo dice il
libro. Useremo *Pinocchio*: 238 mila lettere, quindi più di duecentomila esempi.

Seguiamo il viaggio di un esempio solo, dall'inizio alla fine. Il modello ha davanti 16 segni, spazi compresi: `l povero buratti`. Deve
dire quale viene dopo.

**1. Dalle lettere ai numeri.** La rete sa fare i conti solo coi numeri. Allora c'è una tabella, con una riga di 24 numeri per ogni
lettera: ogni volta che compare una «b» si prende la riga della «b». All'inizio quei numeri sono a caso, e l'addestramento li corregge
come tutti gli altri pesi. La tabella si chiama **embedding**. Le 16 righe, messe in fila, fanno 16 × 24 = 384 numeri: sono gli
ingressi della rete.

**2. Dentro la rete.** C'è uno strato di 512 neuroni, come quelli che conosci: somma pesata, più bias. Cambia solo l'attivazione: al
posto della sigmoide c'è la **ReLU**, la più semplice che esista. Se la somma è negativa risponde 0, se è positiva la lascia com'è.

**3. Dai numeri alla lettera.** In fondo ci sono 69 neuroni, uno per ogni segno che compare nel libro (lettere, maiuscole, spazi,
punteggiatura). Come per le cifre: ognuno dà il suo punteggio. Poi i 69 punteggi diventano **probabilità**, che tutte insieme fanno
100%. Questo passaggio si chiama **softmax**.

**4. Il voto.** Il libro dice che dopo veniva «n». La loss guarda una cosa sola: quanta probabilità il modello aveva dato proprio alla
«n». Tanta, loss bassa. Poca, loss alta. Si chiama **cross-entropy**.

**5. La correzione.** È il solito cerchio: la colpa torna indietro, fino ai numeri della tabella, e tutti i pesi si spostano un po'.
Con due accorgimenti per fare prima: a ogni mossa si guardano 512 esempi presi a caso, non tutti; e la mossa la fa **Adam**, un
ottimizzatore che tiene conto anche delle mosse di prima e regola da solo la lunghezza del passo per ogni peso.

## Proviamo

**Passo 1.** Si va a scuola. L'ultimo decimo del libro resta da parte per l'esame.

```
.venv/bin/python pytorch/05-writer/lesson.py --train
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
238363 lettere, 69 diverse; 234173 pesi; lavora la scheda video
l'esame: le pagine che non studia mai
  mossa      0   loss = 4.287   indovinate  0.9 su 100
  mossa    400   loss = 1.951   indovinate 40.4 su 100
  mossa    800   loss = 1.807   indovinate 44.9 su 100
  mossa   1200   loss = 1.759   indovinate 46.4 su 100
  mossa   1600   loss = 1.744   indovinate 46.9 su 100
  mossa   2000   loss = 1.746   indovinate 47.3 su 100
  mossa   2400   loss = 1.755   indovinate 47.9 su 100
  4 secondi; pesi salvati in pytorch/out/writer.pt, 0.9 MB
```

All'inizio ne indovina una su cento, alla fine quasi una su due, su pagine mai viste. Sono pochi secondi con la scheda video, e poco
più col solo processore. I tuoi numeri possono cambiare un poco.

Prova anche `--moves 6000`: a un certo punto la loss sul testo mai visto smette di scendere e **risale**. È l'overfitting della lezione delle cifre: ha
cominciato a imparare il libro a memoria.
</details>

**Passo 2.** Facciamogli la domanda, una volta sola.

```
.venv/bin/python pytorch/05-writer/lesson.py --next "il povero buratti"
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
dopo «il povero buratti» secondo il modello viene:
  n        96.5%  ███████████████████████████████████████
  spazio    1.5%  █
  a         0.4%
  ,         0.3%
  l         0.2%
```

È quasi sicuro: «n». Ha letto «burattino» tante volte.
</details>

**Passo 3.** Adesso lasciamolo scrivere, lettera dopo lettera.

```
.venv/bin/python pytorch/05-writer/lesson.py --write 300
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
Pinocchio piangendo di come avi su il campanna alla volte di legno
e cescere cove un palci a contra vi pamendo e al Grava per il
cando al buoto, compera il frama, alle in becca e per la
burattina.
— Perchè?
— Perchè il Guandarmi osstamendo a cascone di segnò a perchè per
paverso il burattino sentirsi al burat
```

Non vuol dire niente, eppure guardalo bene: le parole hanno la lunghezza giusta, ci sono gli spazi, le virgole, i trattini dei
dialoghi, e molte parole sono italiane davvero. Nessuno gli ha insegnato cos'è una parola.
</details>

**Passo 4.** Quando scrive, il modello non prende sempre la lettera più probabile: **tira a sorte**, e le più probabili escono più
spesso. La **temperatura** è la manopola di questo sorteggio. Bassa, vincono quasi sempre le favorite. Alta, hanno più speranze anche
le altre. I pesi non cambiano.

```
.venv/bin/python pytorch/05-writer/lesson.py --write 300 --temperature 1.5
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
Pinocchio di nestò
allacchio, tusto in bure, cattracqua di nel le, erziglicando. —
trivutiva che baccianatti! Fhete r'andurei il burattino, vioma
pencheano!
— Vvellore io apirsi menti? — Rrgòzzontrotò per tormigliane in
tadera fuosi!?...» Pi rà renne voletto, una secciparò, soscendosi
e vrate? Se'pito l'ova d
```

Troppo coraggio: diventa un pasticcio. Prova anche 0.3, che è prudente e ripetitivo.
</details>

## Cosa gli manca

Vede 16 lettere e basta: arrivato in fondo a una frase ha già dimenticato com'era cominciata. E ha letto un libro solo. I modelli
come ChatGPT o Claude fanno **lo stesso mestiere**, indovinare il pezzo dopo, con tre differenze:

- vedono all'indietro molte pagine, e scelgono da soli a quali parole dare retta (il meccanismo si chiama **attention**);
- lavorano con pezzi di parola (i **token**) invece che con le lettere;
- hanno miliardi di pesi e hanno letto una biblioteca immensa; poi vengono addestrati ancora, per rispondere alle domande.

L'attention la costruiremo a mano, nel capitolo Palazzo.

## Cosa hai visto

- Scrivere, per un modello, è indovinare il pezzo dopo, tante volte.
- Un testo qualunque è pieno di esempi già pronti.
- Il tuo modello ha 234 mila pesi, in un file da 0,9 megabyte (dentro c'è anche l'elenco delle lettere, senza il quale i numeri non
  vorrebbero dire niente). L'hai fatto tu, in casa.

## Le parole nuove

- **Embedding**: i numeri che rappresentano una lettera (o una parola). Si imparano, come i pesi.
- **ReLU**: un'attivazione: zero se la somma è negativa, altrimenti la somma stessa.
- **Softmax**: trasforma i punteggi in probabilità.
- **Cross-entropy**: la loss di chi deve scegliere fra tante risposte.
- **Contesto** (*context window*): quanto testo vede il modello prima di rispondere.
- **Temperatura**: quanto rischia il modello quando sceglie.
- **Modello linguistico** (*language model*): un modello che indovina come continua un testo.

## Fatto quando…

Hai letto qualche riga scritta dal tuo modello, e sai dire perché sembra italiano ma non ha senso.

*Le avventure di Pinocchio* di Carlo Collodi (1826–1890) è di pubblico dominio. Il testo viene dalla trascrizione di Project
Gutenberg (n. 52484), ridotta al solo racconto.

← [4 · Il file dei pesi](../04-weights-file/README.md) · → [Torna al percorso](../../README.md)
