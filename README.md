# Il mio primo modello

[English version](en/README.md)

**[Apri le lezioni nella pagina](https://manzolo.github.io/MyFirstModel/)**: niente da installare.

**Costruiamo insieme, da zero, un piccolo modello di intelligenza artificiale. E mentre lo costruiamo,
capiamo cosa sono i pesi, la loss, il gradiente, i neuroni e tutte le parole che si sentono dire.**

Con argilla, acqua e sole si fa un mattone. Con tanti mattoni un muro, poi una casa, poi un palazzo. Qui si
parte dall'argilla: un numero solo. Si arriva a un modello che scrive, con i suoi pesi pubblicati e la
ricetta per rifarlo uguale.

**Non serve sapere niente prima**: né matematica, né programmazione, né che cosa sia un modello. Ogni
parola viene spiegata nel momento in cui serve, e ogni idea si prova subito con le mani. Le lezioni dalla 00 alla 14 non
chiedono di installare niente: si fanno **dentro la pagina**, con un Python vero che gira nel browser. Solo le cinque di PyTorch, alla
fine, vanno eseguite sul proprio PC; ma anche quelle si possono seguire leggendo, o guardando i video.

## Prima di fidarti

**Questo progetto è fatto per imparare, prima di tutto da chi l'ha voluto**, che è partito da zero e lo costruisce mentre
studia, con l'aiuto di un'intelligenza artificiale (Claude, di Anthropic). Non l'ha scritto un esperto e **può contenere
errori**: nelle spiegazioni, nel codice, nella traduzione inglese. I programmi sono provati, ma i test trovano solo quello
che qualcuno ha pensato di controllare. Se una cosa non ti torna, potresti avere ragione tu: controllala anche altrove, e se
puoi segnalala.

## Si parte da qui

→ [Lezione 00 · Cosa stiamo per costruire](lessons/00-rule-by-hand/README.md)

## Tre strade, lo stesso percorso

- **Nella pagina**: ogni passo ha il suo pulsante «Esegui» e una casella coi valori da cambiare. Si fa tutto
  con la tastiera (Tab, Invio) o con pochi tocchi.
- **Guardando**: ogni lezione ha il suo video, con gli stessi passi numerati della pagina, un pulsante per
  saltare a ogni passo, sottotitoli e trascrizione. Chi non può o non vuole scrivere segue tutto da lì.
- **Nel terminale**: gli stessi comandi, sugli stessi file. Serve solo Python 3.

La pagina non ha una sua copia delle lezioni: mostra questi stessi file e lancia questi stessi `lesson.py`.
Quello che stampa la pagina è quello che stampa il terminale.

## Com'è fatta una lezione

Sempre uguale: **dove siamo** · **l'idea**, con un'immagine · **il codice**, poche righe spiegate (si può
saltare) · **proviamo**, a passi numerati, ognuno col riquadro «cosa dovresti vedere» da aprire *dopo* aver
provato · **cosa hai visto** · **le parole nuove** · **fatto quando…**

Una lezione, un'idea sola. Ogni lezione riparte dal codice della precedente e aggiunge un pezzo.

## Il percorso

| | Capitolo | Lezioni |
|---|---|---|
| ✅ | **Prima di cominciare** | [00 cosa stiamo per costruire](lessons/00-rule-by-hand/README.md) |
| ✅ | **Argilla**: un numero che impara | [01 una regola con un buco](lessons/01-one-weight/README.md) · [02 quanto sbaglia?](lessons/02-loss/README.md) · [03 la valle](lessons/03-valley/README.md) · [04 la pendenza](lessons/04-slope/README.md) · [05 l'addestramento](lessons/05-training/README.md) · [06 la lunghezza della mossa](lessons/06-learning-rate/README.md) |
| ✅ | **Mattone**: il neurone | [07 due manopole](lessons/07-bias/README.md) · [08 il neurone](lessons/08-neuron/README.md) · [09 sì o no](lessons/09-activation/README.md) |
| ✅ | **Muro**: la rete | [10 un neurone non basta](lessons/10-layers/README.md) · [11 la rete impara da sola](lessons/11-learning-layers/README.md) · [12 la colpa torna indietro](lessons/12-blame/README.md) · [13 la backpropagation](lessons/13-backprop/README.md) · [14 rimonta tu i pezzi](lessons/14-workbench/README.md) |
| ✅ | **In casa, con PyTorch**: sul proprio PC | [1 l'officina](pytorch/01-setup/README.md) · [2 la stessa rete](pytorch/02-same-network/README.md) · [3 le cifre e l'esame](pytorch/03-digits/README.md) · [4 il file dei pesi](pytorch/04-weights-file/README.md) · [5 un modello che scrive](pytorch/05-writer/README.md) |
| ⏳ | **Casa**: dati veri | cifre scritte a mano · capire se ha imparato davvero · il file dei pesi |
| ⏳ | **Palazzo**: un modello che scrive | dal testo ai numeri · indovinare la lettera dopo · embedding · attention · il nostro piccolo GPT |
| ⏳ | **Consegna** | addestrarlo su un testo vero · farlo scrivere · pubblicare i pesi |

Le lezioni 00–14 sono Python puro, con i conti scritti a mano: per questo girano anche nella pagina, e così sarà
per i capitoli in preparazione (⏳). Il capitolo PyTorch invece si fa sul proprio PC, dal terminale: nella pagina si
legge e si guarda. Si può fare subito dopo il Muro. Le parole incontrate fin qui stanno nel [glossario](glossary.md).

## Dal terminale

```
git clone https://github.com/manzolo/MyFirstModel.git
cd MyFirstModel
python3 lessons/00-rule-by-hand/lesson.py
```

Per avere la pagina sul proprio PC, dalla cartella del repo: `python3 tools/serve.py 8000` (oppure `make serve`), poi si
apre `http://localhost:8000`.

## Per chi vuole controllare

```
make test
```

Ogni lezione ha i suoi risultati attesi, calcolati a mano, e ogni riquadro «cosa dovresti vedere» è
confrontato con quello che il comando stampa davvero. (I programmi del capitolo PyTorch hanno i loro
test a parte: `make test-pytorch`.) Poi i test vengono messi alla prova: si rompe apposta
una riga per volta in una copia delle lezioni e si controlla che se ne accorgano. `make check-page` apre la
pagina in un Chrome senza finestra, preme «Esegui» su ogni passo e confronta con il terminale.

## Licenze

Tutto aperto, **tranne la voce dei video**.

- **Codice**: MIT.
- **Testi delle lezioni, figure, copioni e sottotitoli**: CC BY-SA 4.0.
- **Dati**: solo di pubblico dominio o con licenza libera, dichiarata nella lezione che li usa (*Pinocchio* è di pubblico
  dominio, le cifre sono CC BY 4.0).
- **Voce dei video**: è sintetica, fatta con XTTS-v2, la cui licenza (Coqui Public Model License) permette **solo usi non
  commerciali**. Quindi i video, così come sono, non si possono usare a scopo commerciale. Chi ne ha bisogno può rifare la
  voce con un altro programma: copioni e sottotitoli sono qui.

Vedi [`LICENSE`](LICENSE).
