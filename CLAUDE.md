# Il mio primo modello — regole del repo

Il repo dove Andrea **costruisce il suo primo modello e intanto impara**, con Claude accanto; e che poi,
pubblicato, fa fare lo stesso giro a chiunque. Chiesto il 2026-12-25: minima complessità, dal mattone alla
casa, teoria e pratica nella stessa pagina, tutto aperto, fino ai pesi pubblicati. Andrea parte da zero sulle
reti neurali: i termini li ha sentiti, non li ha mai toccati. È **tutto in uno**: non si rimanda ad altri
repo della collana EDU per capire una cosa.

## Apertura

1. `README.md`: la tabella del percorso dice a che capitolo siamo.
2. `git log -5` e `make test`.
3. Chiedi ad Andrea da quale lezione si riprende. Una lezione scritta non è una lezione fatta: è fatta quando
   l'ha provata lui.

## Come si lavora

- **Una lezione alla volta.** Claude la scrive, Andrea la fa, dice dove non torna, Claude riscrive *quella*.
  Non si scrive il capitolo dopo finché quello prima non è chiaro a lui.
- **In chat un passo per messaggio**: il comando, la scommessa, poi si aspetta cosa vede. L'atteso e il
  perché dopo.
- **Dove Andrea inciampa è materiale**: il punto va nella pagina (spiegato meglio) e nel copione del video.
- Se Andrea è fuori e ascolta soltanto: frasi brevi, un'immagine, niente simboli né tabelle.

## Com'è fatta una lezione

Cartella `lessons/NN-name/` con `README.md` (italiano) e `lesson.py`. Ordine fisso della pagina: Perché ci
serve · L'idea · Lo scriviamo · Lo proviamo · La parola nuova · Fatto quando…

- **Un concetto solo.** Se ne servono due, sono due lezioni.
- **Il codice nuovo sta in 5–15 righe**, sotto il segno `# --- new in this lesson`; il file intero resta
  leggibile in una schermata o due. Ogni `lesson.py` è autosufficiente: ricopia quello che serve dalle
  lezioni prima, non importa da loro.
- **Python puro, zero dipendenze**, finché si può. NumPy entra quando i cicli diventano lenti, e lo si dice.
  **Tutto il percorso fino alla Consegna è Python puro + NumPy** (deciso da Andrea il 2026-12-25), con la
  backpropagation scritta a mano fino al piccolo GPT: così ogni lezione gira anche nella pagina. PyTorch nel
  browser non gira: ha il suo capitolo finale «In casa, con PyTorch» (chiesto lo stesso giorno), da terminale,
  col venv del progetto.
- **Si prova senza editor**: ogni valore da cambiare è un argomento (`--w`, `--lr`). Un comando per passo.
  È una regola di accessibilità, non una comodità: il percorso deve poterlo fare chi usa solo la tastiera, o
  poco anche quella.
- **I passi sono numerati** e ognuno ha l'uscita vera in un `<details>` «Atteso». L'uscita si incolla da
  un'esecuzione vera, non si scrive a memoria; se il codice cambia, si rilancia e si riincolla.
- **Una parola nuova entra solo nella lezione che la costruisce**, e da lì in `glossary.md`. Non si usa un
  termine che non è ancora nato; se serve, si dice in parole.
- **Un'immagine concreta per lezione**, presa dalla vita (i passi e i chilometri, la valle nella nebbia).
- Seme fisso ovunque ci sia del caso: stesso comando, stessa uscita, sempre.
- Codice, nomi di file e uscita dei programmi in inglese; lezioni in italiano. La versione inglese delle
  pagine si fa a capitolo chiuso.

## La pagina

`index.html` + `site/`: sito statico senza build, pensato per GitHub Pages. Mostra i Markdown del repo
(`#lessons/NN-name/README.md`) e trasforma in comando eseguibile ogni blocco di codice fatto di una sola riga
`python3 lessons/NN-name/lesson.py …`. Python è Pyodide in un worker, caricato dalla CDN (serve la rete);
chiama `main(argv)` dello stesso `lesson.py`. In locale: `make serve`.

- **Ogni «Passo N» ha il suo blocco comando**, fuori dal riquadro «Atteso» (lo controlla `tests/site.test.mjs`).
- Le lezioni usano solo il Markdown che `site/markdown.js` capisce: titoli, paragrafi, elenchi `- `, tabelle,
  blocchi di codice, `<details><summary>`, grassetto, corsivo, codice, link. Serve altro → si aggiunge al
  renderer col suo test, non si aggira.
- Ogni `lesson.py` deve avere `main(argv=None)` e non leggere da tastiera né da file fuori dalla sua cartella.
- Una lezione lunga da eseguire deve stampare mentre lavora: la pagina mostra l'uscita riga per riga e ha il
  pulsante «Ferma».
- **Da misurare prima di prometterlo**: quanto ci mette il browser ad addestrare il modello finale.

## Test

`make test` prima di ogni commit. Due parti:

- `tests/test_lessons.py`: per ogni lezione, ingressi noti e risultati calcolati a mano (il conto sta nel
  commento), più gli argomenti sbagliati che devono essere respinti col loro messaggio.
- Nello stesso file, `Pages`: ogni riquadro «Atteso» sotto un comando è confrontato con l'uscita vera.
- `tests/mutants.py`: per ogni lezione almeno un difetto introdotto. Prima la controprova (la copia identica
  deve passare), poi il difetto (deve fallire). Lezione nuova → almeno un mutante nuovo sulla riga che conta.
- `tests/site.test.mjs` (Node, senza dipendenze): il renderer, e che ogni lezione resti dentro quello che sa.
- `make check-page`, dopo ogni modifica a `site/` o a una lezione: Chrome senza finestra, «Esegui» su ogni
  passo, confronto col terminale, valore sbagliato, «Ferma», schermo stretto. Non sta in `make test` perché
  vuole Chrome e la rete.

## Video

Regole e formato in `video/README.md`. Un video per lezione, stessi passi numerati della pagina; si girano
con la skill `cameraman` dopo che il capitolo è stato fatto da Andrea.

## Pubblicazione

Il repo resta **locale e privato** finché Andrea non ha finito il giro. Niente push né repo su GitHub senza
il suo sì. Autore dei commit: `Andrea Manzi <manzolo@libero.it>`, direttamente su `main`.
Lo stato del progetto sta in `~/Workspaces/GemelloDigitaleManzolo/20_Progetti/my-first-model.md`.
