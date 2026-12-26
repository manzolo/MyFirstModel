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

- **Chi legge non sa niente.** La prima stesura (2026-12-25, quattro lezioni) partiva da «peso» e «loss» senza dire cos'è
  un modello: Andrea si è fermato alla prima lezione («non ci capisco già niente»). Si prende per mano: ogni lezione comincia
  da dove si è arrivati, spiega perché serve il pezzo nuovo, e solo dopo lo nomina.
- Una lezione scritta non è una lezione fatta: è fatta quando l'ha provata Andrea. Dove inciampa è materiale: si
  riscrive *quella* pagina, e se serve si rigira il video.
- In chat, facendo una lezione insieme: un passo per messaggio, poi si aspetta cosa vede.
- Se Andrea è fuori e ascolta soltanto: frasi brevi, un'immagine, niente simboli né tabelle.

## Com'è fatta una lezione

Cartella `lessons/NN-name/` con `README.md` (italiano), `lesson.py` e le figure SVG (`tools/figures.py`, dagli stessi
numeri delle lezioni). Ordine fisso: Dove siamo · L'idea · Il codice · Proviamo · Cosa hai visto · Le parole nuove · Fatto
quando…

- **Un'idea sola per lezione.** Se ne servono due, sono due lezioni.
- **Una parola tecnica non si usa prima di averla costruita**; nasce in una lezione e da lì entra in `glossary.md`.
- **Un esempio concreto dalla vita** (passi e chilometri, scontrini della pizzeria, interruttori e lampadina), tenuto per
  più lezioni di fila: cambiare esempio costa fatica a chi impara.
- **Il codice nuovo sta in poche righe**, sotto `# --- new in this lesson`, ed è spiegato nella pagina; si può saltare.
  Ogni `lesson.py` è autosufficiente: ricopia quello che serve, non importa dalle altre lezioni.
- **Python puro**, NumPy quando i cicli diventano lenti (e lo si dice). Fino alla Consegna niente altro, così tutto gira nella
  pagina. PyTorch nel browser non gira: ha un capitolo suo, da terminale, col venv del progetto.
- **Si prova senza editor**: ogni valore è un argomento (`--weight`, `--lr`), un comando per passo. È accessibilità.
- **L'uscita vera nei riquadri**: sotto `<!-- expected -->` la incolla `make expected`; mai a mano. I numeri citati nel testo
  intorno vanno riletti contro il riquadro.
- Righe stampate entro 74 caratteri: oltre, nella pagina escono dal riquadro.
- Seme fisso ovunque ci sia del caso. Codice e nomi di file in inglese; **quello che il programma stampa è in italiano**.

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
- Un clic su un link a un `.py` apre il codice in una finestra a colori (`site/highlight.js`). Mette in evidenza il pezzo sotto
  `# --- new in this lesson`, fino al titolo `# ---` seguente o alle funzioni che leggono i valori: quel commento non si toglie.
- **Da misurare prima di prometterlo**: quanto ci mette il browser ad addestrare il modello finale.

## L'inglese

Sta tutto in `en/`, con gli stessi percorsi dell'italiano (`en/lessons/NN-name/README.md`); la pagina cambia lingua da sola e
ha il link all'altra versione. **L'italiano è l'originale**: si scrive e si corregge prima lì.

- Le pagine (`en/**/README.md`) sono tradotte a mano. Cambia una pagina italiana → si riporta la modifica in quella inglese.
- I programmi e le figure in `en/` **non si toccano mai a mano**: li genera `make english` dalla tabella di frasi in
  `tools/english.py`. Frase nuova in un `lesson.py` → riga nuova nella tabella (se una frase tradotta sparisce, il comando si
  ferma e lo dice; una frase nuova non tradotta resta in italiano: rileggere l'uscita).
- `make expected` riempie i riquadri nelle due lingue; `make test` controlla che comandi e numeri siano gli stessi.
- I video sono uno solo: voce e pagina italiane, sottotitoli e trascrizione inglesi. *Pinocchio* resta in italiano.

## Il capitolo PyTorch

`pytorch/NN-name/`: si lancia dal terminale con `.venv/bin/python` (venv del progetto: `torch`, `numpy`), mai nella pagina, che
lo mostra soltanto. I dati stanno in `pytorch/data/`, i pesi prodotti in `pytorch/out/` (fuori da git). Riquadri con
`make expected-pytorch`, test con `make test-pytorch`. I video filmano la pagina con le uscite vere: la VM non ha la scheda video.

## Test

`make test` prima di ogni commit. Due parti:

- `tests/test_lessons.py`: per ogni lezione, ingressi noti e risultati calcolati a mano (il conto sta nel
  commento), più gli argomenti sbagliati che devono essere respinti col loro messaggio.
- Nello stesso file, `Pages`: ogni riquadro «Atteso» sotto un comando è confrontato con l'uscita vera.
- `tests/mutants.py`: per ogni lezione almeno un difetto introdotto. Prima la controprova (la copia identica
  deve passare), poi il difetto (deve fallire). Lezione nuova → almeno un mutante nuovo sulla riga che conta.
- `tests/site.test.mjs` (Node, senza dipendenze): il renderer, e che ogni lezione resti dentro quello che sa.
- `make check-page` (tre parti insieme, un paio di minuti), dopo ogni modifica a `site/` o a una lezione: Chrome senza finestra, «Esegui» su ogni
  passo, confronto col terminale, valore sbagliato, «Ferma», schermo stretto, ogni video col suo salto ai passi. Non sta in `make test` perché
  vuole Chrome e la rete.

## Video

Procedura in `video/README.md`. Un video per lezione, stessi passi numerati della pagina. Cambia il testo o l'uscita di una
lezione → si rilegge il suo copione in `video/clips/` e, se serve, si rigira quel video soltanto.

## Pubblicazione

Dal 2026-12-26 il repo è su GitHub come **bozza privata** (`manzolo/MyFirstModel`), per scelta di Andrea. Renderlo pubblico,
accendere Pages o pubblicare i video: solo a giro finito e con il suo sì. Gli mp4 restano fuori da git.
Autore dei commit: `Andrea Manzi <manzolo@libero.it>`, direttamente su `main`.
Lo stato del progetto sta in `~/Workspaces/GemelloDigitaleManzolo/20_Progetti/my-first-model.md`.
