# Il mio primo modello

**Costruiamo insieme, da zero, un piccolo modello di intelligenza artificiale. E mentre lo costruiamo,
capiamo cosa sono i pesi, la loss, il gradiente, i token e tutte le parole che si sentono dire.**

Con argilla, acqua e sole si fa un mattone. Con tanti mattoni un muro, poi una casa, poi un palazzo. Qui si
parte dall'argilla: un numero solo. Si arriva a un modello che scrive, con i suoi pesi pubblicati e la
ricetta per rifarlo uguale.

Non serve sapere niente prima, e non serve installare niente: le lezioni si fanno **dentro la pagina**, con
un Python vero che gira nel browser. Nessuna scheda grafica: il modello si addestra su un PC qualunque.

## Tre strade, lo stesso percorso

- **Nella pagina**: ogni passo ha il suo pulsante «Esegui» e una casella coi valori da cambiare. Si fa tutto
  con la tastiera (Tab, Invio) o con pochi tocchi.
- **Nel terminale**: gli stessi comandi, sugli stessi file. Serve solo Python 3.
- **Guardando**: ogni lezione ha il suo video, con gli stessi passi numerati della pagina, sottotitoli e
  trascrizione. Chi non può o non vuole scrivere segue tutto da lì e non perde niente.

La pagina non ha una sua copia delle lezioni: mostra questi stessi file e lancia questi stessi `lesson.py`.
Quello che stampa la pagina è quello che stampa il terminale.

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
| ⏳ | **Consegna** | 16 addestrarlo su un testo vero · 17 farlo scrivere · 18 pesi e pubblicazione |
| ⏳ | **In casa, con PyTorch** | 19 lo stesso modello riscritto in PyTorch · 20 la scheda grafica · 21 un modello più grande · 22 quantizzarlo e usarlo |

Fino alla Consegna tutto è Python puro e poi NumPy, con i conti scritti a mano: per questo gira anche nella
pagina. L'ultimo capitolo si fa sul proprio PC, da terminale: è l'attrezzo che si usa davvero, e a quel punto
si sa cosa fa sotto.

Le parole incontrate fin qui: [glossario](glossary.md).

## Si parte

Apri [la lezione 00](lessons/00-one-weight/README.md).

Oppure dal terminale:

```
git clone <questo repo>
cd MyFirstModel
python3 lessons/00-one-weight/lesson.py
```

Per avere la pagina sul proprio PC: `make serve`, poi `http://localhost:8000`.

## Per chi vuole controllare

```
make test
```

Ogni lezione ha i suoi risultati attesi, calcolati a mano, e ogni riquadro «Atteso» viene confrontato con
quello che il comando stampa davvero. Poi i test vengono messi alla prova: si rompe apposta una riga per
volta in una copia delle lezioni e si controlla che se ne accorgano. `make check-page` apre la pagina in un
Chrome senza finestra, preme «Esegui» su ogni passo e confronta con il terminale.

## Licenze

Tutto aperto. Codice: MIT. Testi delle lezioni: CC BY-SA 4.0. Dati: solo di pubblico dominio o con licenza
libera, dichiarata nella lezione che li usa. Vedi [`LICENSE`](LICENSE).
