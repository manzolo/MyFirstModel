# Il mio primo modello

**Costruiamo insieme, da zero, un piccolo modello di intelligenza artificiale. E mentre lo costruiamo,
capiamo cosa sono i pesi, la loss, il gradiente, i token e tutte le parole che si sentono dire.**

Con argilla, acqua e sole si fa un mattone. Con tanti mattoni un muro, poi una casa, poi un palazzo. Qui si
parte dall'argilla: un numero solo. Si arriva a un modello che scrive, con i suoi pesi pubblicati e la
ricetta per rifarlo uguale.

Non serve sapere niente prima. Serve un computer con Python 3 e un terminale. Nessuna libreria da installare
per i primi capitoli, nessuna scheda grafica: il modello finale si addestra su un PC qualunque in pochi minuti.

## Due strade, lo stesso percorso

- **Farlo**: apri la lezione, leggi, lanci il comando, cambi un valore e guardi cosa succede.
- **Guardarlo**: ogni lezione ha il suo video, con gli stessi passi numerati della pagina, sottotitoli e
  trascrizione. Chi non può o non vuole scrivere segue tutto da lì e non perde niente.

Anche la strada del fare chiede poche mani: ogni lezione è **un comando solo**, i valori da provare si
passano sulla riga di comando (`--w 0.8`), non c'è bisogno di aprire un editor né di usare il mouse.

## Com'è fatta una lezione

Sempre uguale: **perché ci serve** · **l'idea** · **lo scriviamo** · **lo proviamo** (passi numerati, ognuno
con l'uscita attesa chiusa in un riquadro da aprire *dopo* aver provato) · **la parola nuova** · **fatto quando…**

Ogni lezione riparte dal file della precedente e aggiunge un pezzo, segnato con `# --- new in this lesson`.

## Il percorso

| | Capitolo | Lezioni |
|---|---|---|
| ✅ | **Argilla** | [00 un numero, un peso](lessons/00-one-weight/README.md) · [01 l'errore](lessons/01-loss/README.md) · [02 la pendenza](lessons/02-slope/README.md) · [03 l'addestramento](lessons/03-training/README.md) |
| ⏳ | **Mattone** | 04 il neurone · 05 perché serve l'attivazione |
| ⏳ | **Muro** | 06 uno strato, poi due · 07 la backpropagation |
| ⏳ | **Casa** | 08 dati veri: cifre scritte a mano · 09 validazione e overfitting · 10 il file dei pesi |
| ⏳ | **Palazzo** | 11 token · 12 indovinare la lettera dopo · 13 embedding · 14 attention · 15 il nostro piccolo GPT |
| ⏳ | **Consegna** | 16 addestrarlo su un testo vero · 17 farlo scrivere · 18 pesi e pubblicazione · 19 quantizzazione |

Le parole incontrate fin qui: [glossario](glossary.md).

## Si parte

```
git clone <questo repo>
cd MyFirstModel
python3 lessons/00-one-weight/lesson.py
```

Poi apri [la lezione 00](lessons/00-one-weight/README.md).

## Per chi vuole controllare

```
make test
```

Ogni lezione ha i suoi risultati attesi, calcolati a mano. Poi i test vengono messi alla prova: si rompe
apposta una riga per volta in una copia delle lezioni e si controlla che se ne accorgano.

## Licenze

Tutto aperto. Codice: MIT. Testi delle lezioni: CC BY-SA 4.0. Dati: solo di pubblico dominio o con licenza
libera, dichiarata nella lezione che li usa. Vedi [`LICENSE`](LICENSE).
