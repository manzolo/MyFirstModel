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

Seguiamo il viaggio di un esempio. Ci sono tre pezzi nuovi, uno per tappa.

**Le lettere non sono numeri.** Allora a ogni lettera diamo un gruppetto di 24 numeri, a caso all'inizio, e li lasciamo correggere
dall'addestramento come tutti gli altri pesi. Si chiama **embedding**. Le 16 lettere, messe in fila, diventano 16 × 24 = 384 numeri:
sono gli ingressi della rete.

Poi c'è uno strato di 512 neuroni, come quelli che conosci. Cambia solo l'attivazione: al posto della sigmoide c'è la **ReLU**, la più
semplice che esista. Se la somma è negativa risponde 0, se è positiva la lascia com'è.

**La risposta è una fra 69** (tutte le lettere, maiuscole, spazi e punteggiatura). Come per le cifre: un neurone finale per ognuna.
Poi i 69 punteggi si trasformano in **probabilità** che sommate fanno 100%. Questa trasformazione si chiama **softmax**.

**La loss** qui guarda una cosa sola: quanta probabilità il modello aveva dato alla lettera giusta. Tanta, loss bassa. Poca, loss
alta. Si chiama **cross-entropy**.

Tutto il resto è il solito cerchio, con due accorgimenti per fare prima: a ogni mossa non si guardano tutti gli esempi ma 512 presi a
caso, e la mossa la fa **Adam**, un ottimizzatore che regola da solo la lunghezza del passo per ogni peso.

## Proviamo

**Passo 1.** Si va a scuola. L'ultimo decimo del libro resta da parte per l'esame.

```
.venv/bin/python pytorch/05-writer/lesson.py --train
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
238363 lettere, 69 diverse; 234173 pesi; lavora la scheda video
  mossa      0   loss = 4.287   lettere indovinate nel testo mai visto:  0.9%
  mossa    400   loss = 1.951   lettere indovinate nel testo mai visto: 40.4%
  mossa    800   loss = 1.808   lettere indovinate nel testo mai visto: 44.8%
  mossa   1200   loss = 1.758   lettere indovinate nel testo mai visto: 46.3%
  mossa   1600   loss = 1.743   lettere indovinate nel testo mai visto: 46.8%
  mossa   2000   loss = 1.747   lettere indovinate nel testo mai visto: 47.1%
  mossa   2400   loss = 1.751   lettere indovinate nel testo mai visto: 48.1%
  4 secondi; pesi salvati in pytorch/out/writer.pt, 0.9 MB
```

All'inizio ne indovina una su cento, alla fine quasi una su due, su pagine mai viste. Sono pochi secondi con la scheda video, e poco
più col solo processore. I tuoi numeri possono cambiare un poco.

Prova anche `--moves 6000`: a un certo punto la loss sul testo mai visto smette di scendere e **risale**. È l'overfitting della lezione 3: ha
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
  n        94.9%  ██████████████████████████████████████
  spazio    2.3%  █
  ,         0.5%
  ?         0.4%
  l         0.3%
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
Pinocchio piangendo di come di assere a la formarsa e tutto passi, e
stalimente. Pinocchio andò il burattino che le mani legno in non soto di
prangere al Grava arla teni cape di mentire di grossa.
— Perchè?
— Perchè il Guandarmo al cammina di ascere un saltano per la passere a cuo
nammane. Gette la volta di d
```

Non vuol dire niente, eppure guardalo bene: le parole hanno la lunghezza giusta, ci sono gli spazi, le virgole, i trattini dei
dialoghi, e molte parole sono italiane davvero. Nessuno gli ha insegnato cos'è una parola.
</details>

**Passo 4.** C'è una manopola per quando scrive: la **temperatura**. Bassa, sceglie quasi sempre la lettera più probabile. Alta, osa.

```
.venv/bin/python pytorch/05-writer/lesson.py --write 300 --temperature 1.5
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
Pinocchio pirnava labrico!...»
quatti sempre, mancorno, di tente là gridlo...
Ma —Uteprume! —
Sombacitandi: di hetrare? — rivverdendatisto:
INoma pen iarimi, Puvero! e io apresi menti? — Rriò sontrle, pezzondisper
dei trosinario»
— Inè ci Pincunconivione tacco prese gli ripolli, intre cova settì,
quanch' in c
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
