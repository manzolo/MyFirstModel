#!/usr/bin/env python3
"""Make the English programs and pictures (en/) from the Italian ones.

The code is written once, in lessons/ and pytorch/. Here is only the table of
the sentences: Italian -> English. Never edit en/**/lesson.py or en/**/*.svg by
hand: change the table and run this again. The English pages (en/**/README.md)
are written by hand.

Usage: python3 tools/english.py            write the files
       python3 tools/english.py --check    fail if a file in en/ is not up to date
"""
import ast
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Used wherever they occur. Longer sentences first: a short one may be part of a long one.
COMMON = [
    ("non può essere negativo: {text}", "cannot be negative: {text}"),
    ("deve essere maggiore di 0: {text}", "must be greater than 0: {text}"),
    ("deve essere almeno 1: {text}", "must be at least 1: {text}"),
    ("da 1 a 8: {text}", "from 1 to 8: {text}"),
    ("il peso da provare (0.5 se non lo dici)", "the weight to try (0.5 if you don't say)"),
    ("il peso di partenza (0 se non lo dici)", "the starting weight (0 if you don't say)"),
    ("il peso di partenza (0)", "the starting weight (0)"),
    ("quante mosse fare", "how many moves to make"),
    ("il seme dei numeri casuali di partenza", "the seed of the random starting numbers"),
    ("quanti neuroni nel primo strato", "how many neurons in the first layer"),
    ("con o senza attivazione", "with or without activation"),
    ("confronta le pendenze dei due metodi, senza addestrare", "compare the slopes of the two methods, no training"),
    ("learning rate: lunghezza della mossa", "learning rate: length of the move"),
    ("lunghezza della mossa", "length of the move"),
    ("  interruttori   lampadina   il neurone dice", "  switches       lamp        the neuron says"),
    ("  interruttori   lampadina   la rete dice", "  switches       lamp        the network says"),
    ("  pizze   pagato   il modello dice", " pizzas     paid    the model says"),
    ("il file dei pesi non c'è ancora: prima lancia --train", "there is no weights file yet: run --train first"),
    ("  mossa {", "  move {"),
    ("peso = {", "weight = {"),
]

PROGRAMS = {
    "lessons/00-rule-by-hand": [
        ("Un programma normale: la regola la scrive una persona.", "A normal program: a person writes the rule."),
        ("quanti passi (4000 se non lo dici)", "how many steps (4000 if you don't say)"),
        ("mostra quattro camminate misurate", "show four measured walks"),
        ("Quattro camminate misurate (nessuno ci ha detto quanto è lungo il passo):",
         "Four measured walks (nobody told us how long a step is):"),
        ("{steps} passi  ->", "{steps} steps  ->"),
        ("{args.steps} passi sono", "{args.steps} steps are"),
        ("(regola scritta a mano: un passo = {STRIDE} metri)", "(rule written by hand: one step = {STRIDE} metres)"),
    ],
    "lessons/01-one-weight": [
        ("Prova un peso a mano.", "Try a weight by hand."),
        ("{steps} mila passi", "{steps} thousand steps"),
        ("    vero     {", "    true     {"),
        ("    modello  {", "    model    {"),
        ("sbaglia di", "off by"),
    ],
    "lessons/02-loss": [
        ("Misura quanto sbaglia un peso.", "Measure how wrong a weight is."),
        ("  passi (mila)   vero   modello   sbaglio   al quadrato", "     thousands   true     model   mistake       squared"),
        ("somma dei quadrati", "sum of the squares"),
        ("diviso 4 = la loss", "divided by 4 = the loss"),
    ],
    "lessons/03-valley": [
        ("Guarda la loss di tanti pesi in fila.", "Look at the loss of many weights in a row."),
        ("primo peso (0 se non lo dici)", "first weight (0 if you don't say)"),
        ("ultimo peso (1.5)", "last weight (1.5)"),
        ("distanza fra un peso e il successivo (0.1)", "distance from one weight to the next (0.1)"),
        ("quanti tentativi servono con questo numero di pesi", "how many attempts it takes with this many weights"),
        ("un numero di {len(text)} cifre", "a number with {len(text)} digits"),
        ("16 valori da provare per ognuno di {args.how_many} pesi", "16 values to try for each of {args.how_many} weights"),
        ("tentativi necessari:", "attempts needed:"),
        ("--to deve essere maggiore di --from", "--to must be greater than --from"),
        ("troppe righe: allarga --step o restringi l'intervallo", "too many rows: widen --step or narrow the range"),
        ("<- il più basso", "<- the lowest"),
        ("  peso {", "  weight {"),
    ],
    "lessons/04-slope": [
        ("Senti la pendenza della loss sotto un peso.", "Feel the slope of the loss under a weight."),
        ("un pelo a sinistra (peso {", "a hair to the left  (weight {"),
        ("un pelo a destra   (peso {", "a hair to the right (weight {"),
        ("pendenza = {", "slope = {"),
        ("è piatto: sei sul fondo della valle", "it is flat: you are at the bottom of the valley"),
        ("se il peso aumenta, la loss scende: il peso deve crescere", "if the weight grows, the loss drops: the weight must grow"),
        ("se il peso aumenta, la loss sale: il peso deve calare", "if the weight grows, the loss rises: the weight must shrink"),
    ],
    "lessons/05-training": [
        ("Lascia che il peso impari da solo.", "Let the weight learn by itself."),
    ],
    "lessons/06-learning-rate": [
        ("Scegli la lunghezza della mossa.", "Choose the length of the move."),
        ("   peso = {weight:12.4f}", "  weight = {weight:12.4f}"),
        ("la loss è salita: mosse troppo lunghe", "the loss went up: the moves are too long"),
        ("la loss scende ma non è ancora sul fondo (0.0068)", "the loss is going down but is not at the bottom yet (0.0068)"),
        ("arrivato sul fondo", "reached the bottom"),
    ],
    "lessons/07-bias": [
        ("Scopri il prezzo della pizza e della consegna dagli scontrini.",
         "Find the price of a pizza and of the delivery from the receipts."),
        ("tieni il bias fermo a zero: solo il peso impara", "keep the bias at zero: only the weight learns"),
        ("per il modello: una pizza costa {w:.2f} euro, la consegna {b:.2f} euro",
         "for the model: a pizza costs {w:.2f} euros, the delivery {b:.2f} euros"),
    ],
    "lessons/08-neuron": [
        ("Un neurone scopre il listino dagli scontrini.", "A neuron works out the price list from the receipts."),
        ("un ordine nuovo: quante pizze", "a new order: how many pizzas"),
        ("un ordine nuovo: quante bibite", "a new order: how many drinks"),
        ("per il modello: pizza {weights[0]:.2f} euro, bibita {weights[1]:.2f} euro, consegna {bias:.2f} euro",
         "for the model: pizza {weights[0]:.2f} euros, drink {weights[1]:.2f} euros, delivery {bias:.2f} euros"),
        ("ordine mai visto, {args.pizzas} pizze e {args.drinks} bibite: il modello dice {bill:.2f} euro",
         "an order never seen, {args.pizzas} pizzas and {args.drinks} drinks: the model says {bill:.2f}"),
    ],
    "lessons/09-activation": [
        ("Un neurone impara quando si accende la lampadina.", "A neuron learns when the lamp is on."),
        ("series = in serie, parallel = in parallelo", "how the two switches are wired"),
        ("(1.0; senza attivazione 0.1)", "(1.0; without activation 0.1)"),
        ('"in serie"', '"in series"'),
        ('"in parallelo"', '"in parallel"'),
        ("due interruttori {name}, attivazione:", "two switches {name}, activation:"),
        ("'sigmoide'", "'sigmoid'"),
        ("'nessuna'", "'none'"),
    ],
    "lessons/10-layers": [
        ("La luce delle scale: un neurone solo non ce la fa, tre sì.", "The staircase light: one neuron can't do it, three can."),
        ("prova con un neurone solo, addestrato", "try with a single neuron, trained"),
        ("mostra cosa dicono i due neuroni del primo strato", "show what the two neurons of the first layer say"),
        ("un neurone solo, dopo 2000 mosse di addestramento", "a single neuron, after 2000 training moves"),
        ("(non scende sotto 0.25: risponde «boh» a tutto)", "(never below 0.25: it says “no idea” to everything)"),
        ("tre neuroni in due strati, pesi scelti a mano", "three neurons in two layers, weights chosen by hand"),
        ("  interruttori   almeno uno?   tutti e due?   la rete dice   lampadina",
         "  switches       any closed?   both closed?   network says   lamp"),
    ],
    "lessons/11-learning-layers": [
        ("La rete trova da sola i pesi per la luce delle scale.", "The network finds its own weights for the staircase light."),
        ("(2.0; senza attivazione 0.05)", "(2.0; without activation 0.05)"),
        ("rete con {args.hidden} neuroni nel primo strato: {len(weights)} pesi, seme {args.seed}",
         "network with {args.hidden} hidden neurons: {len(weights)} weights, seed {args.seed}"),
        ("ha imparato\" if", "it has learned\" if"),
        ("non ha imparato (prova un altro --seed, oppure --hidden 3)", "it has not learned (try another --seed, or --hidden 3)"),
    ],
    "lessons/12-blame": [
        ("Le pendenze con una formula, invece che a tentativi.", "The slopes from a formula, instead of by nudging."),
        ("il viaggio di un esempio solo, coi numeri", "the journey of a single example, with its numbers"),
        ("formula, o a tentativi (nudge)", "formula, or by nudging (nudge)"),
        ("esempio: interruttori 1 e 0, la risposta giusta è 0", "example: switches 1 and 0, the right answer is 0"),
        ("pesi: w = [", "weights: w = ["),
        ('"andata"', '"forward"'),
        ('"ritorno"', '"backward"'),
        ("  somma    = ", "  sum      = "),
        ("  risposta = sigmoide(", "  answer   = sigmoid("),
        ("  tappa 1, dalla loss:     ", "  stage 1, from the loss:  "),
        ("  tappa 2, la sigmoide:    ", "  stage 2, the sigmoid:    "),
        ("  tappa 3, al peso 1:      ", "  stage 3, to weight 1:    "),
        ("           al peso 2:      ", "           to weight 2:    "),
        ("           al bias:        ", "           to the bias:    "),
        ("pendenze con i pesi w =", "slopes with the weights w ="),
        ("              a tentativi   con la formula", "               by nudging   by the formula"),
        ("  peso 1      ", "  weight 1    "),
        ("  peso 2      ", "  weight 2    "),
        ("calcoli del neurone: {nudge_calls} a tentativi, {formula_calls} con la formula",
         "neuron computed: {nudge_calls} times by nudging, {formula_calls} by the formula"),
        ('"con la formula" if', '"by the formula" if'),
        ('else "a tentativi"', 'else "by nudging"'),
        ("due interruttori in serie, pendenze {name}, {args.moves} mosse", "two switches in series, slopes {name}, {args.moves} moves"),
        ("calcoli del neurone durante l'addestramento: {used}", "times the neuron was computed during training: {used}"),
    ],
    "lessons/13-backprop": [
        ("La backpropagation: tutte le pendenze in un colpo solo.", "Backpropagation: all the slopes in one go."),
        ("backprop, o a tentativi (nudge)", "backprop, or by nudging (nudge)"),
        ("le {len(weights)} pendenze della rete, pesi di partenza del seme {args.seed}",
         "the {len(weights)} slopes of the network, starting weights from seed {args.seed}"),
        ("   peso   a tentativi   backpropagation", " weight    by nudging   backpropagation"),
        ("differenza più grande:", "largest difference:"),
        ("calcoli della rete: {nudge_calls} a tentativi, {backprop_calls} con la backpropagation",
         "network computed: {nudge_calls} times by nudging, {backprop_calls} by backpropagation"),
        ('else "a tentativi"', 'else "by nudging"'),
        ("{args.hidden} neuroni nel primo strato, {len(weights)} pesi, {args.moves} mosse",
         "{args.hidden} neurons in the first layer, {len(weights)} weights, {args.moves} moves"),
        ("pendenze: {name}", "slopes: {name}"),
        ("calcoli della rete durante l'addestramento: {used}", "times the network was computed during training: {used}"),
    ],
    "lessons/14-workbench": [
        ("media degli sbagli al quadrato", "average of the squared mistakes"),
        ("somma degli sbagli, col loro segno", "sum of the mistakes, signs included"),
        ("lo sbaglio del primo esempio soltanto", "the mistake on the first example only"),
        ("loss un pelo a destra", "loss a hair to the right"),
        ("(loss a destra + loss a sinistra) / 2 peli", "(loss on the right + loss on the left) / 2 hairs"),
        ("(loss a destra - loss a sinistra) / 2 peli", "(loss on the right - loss on the left) / 2 hairs"),
        ("peso - learning rate x pendenza", "weight - learning rate x slope"),
        ("peso + learning rate x pendenza", "weight + learning rate x slope"),
        ('"peso - learning rate"', '"weight - learning rate"'),
        ('"il modello"', '"the model"'),
        ('"la loss"', '"the loss"'),
        ('"la pendenza"', '"the slope"'),
        ('"la mossa"', '"the move"'),
        ("servono quattro cifre fra 1 e 3, per esempio 1111: {text}", "it takes four digits from 1 to 3, for example 1111: {text}"),
        ("Rimonta l'addestramento: quattro buchi, tre pezzi per ognuno.",
         "Put the training back together: four holes, three pieces for each."),
        ("mostra i pezzi fra cui scegliere", "show the pieces to choose from"),
        ("un pezzo per buco, per esempio 1111", "one piece per hole, for example 1111"),
        ("buco {number}", "hole {number}"),
        ("l'addestramento è esploso: i pesi sono diventati enormi", "the training blew up: the weights became enormous"),
        ("funziona! una pizza {w:.2f} euro, la consegna {b:.2f} euro", "it works! a pizza {w:.2f} euros, the delivery {b:.2f} euros"),
        ("non ha imparato: sbaglia fino a {worst:.2f} euro", "it has not learned: off by up to {worst:.2f} euros"),
    ],
    "pytorch/01-setup": [
        ("PyTorch c'è? E la scheda video?", "Is PyTorch there? And the graphics card?"),
        ("lato delle tabelle da moltiplicare", "side of the tables to multiply"),
        ("--size: da 1 a 10000", "--size: from 1 to 10000"),
        ("moltiplico due tabelle da {args.size} x {args.size} numeri", "multiplying two tables of {args.size} x {args.size} numbers"),
        ("  processore:    ", "  processor:     "),
        ("  scheda video:  {", "  graphics card: {"),
        ("millesimi di secondo", "milliseconds"),
        ("la scheda video è {cpu / gpu:.1f} volte più veloce", "the graphics card is {cpu / gpu:.1f} times faster"),
        ("qui il processore è {gpu / cpu:.1f} volte più veloce", "here the processor is {gpu / cpu:.1f} times faster"),
        ("  scheda video:  non c'è, o PyTorch non la vede. Va bene lo stesso: si usa il processore",
         "  graphics card: none, or PyTorch cannot see it. That is fine: the processor will do"),
    ],
    "pytorch/02-same-network": [
        ("La rete della luce delle scale, in PyTorch.", "The network of the staircase light, in PyTorch."),
        ("confronta le pendenze con quelle fatte a mano", "compare the slopes with the ones made by hand"),
        ("seme della partenza a caso", "seed of the random start"),
        ("--moves non può essere negativo e --lr deve essere maggiore di 0", "--moves cannot be negative and --lr must be greater than 0"),
        ("   peso   fatte a mano    con PyTorch", " weight        by hand   with PyTorch"),
        ("sono le stesse pendenze", "they are the same slopes"),
        ("attenzione: sono diverse", "careful: they differ"),
        ("stessi pesi di partenza della lezione 13 (seme {args.seed}), {args.moves} mosse",
         "same starting weights as lesson 13 (seed {args.seed}), {args.moves} moves"),
    ],
    "pytorch/03-digits": [
        ("Riconoscere le cifre scritte a mano.", "Recognise handwritten digits."),
        ("mostra N cifre e basta", "just show N digits"),
        ("cifre su cui studiare (da 10 a 1400)", "digits to study (from 10 to 1400)"),
        ("neuroni nel primo strato (32)", "neurons in the first layer (32)"),
        ("--examples da 10 a 1400, --hidden da 1 a 1000, --moves da 0 in su",
         "--examples from 10 to 1400, --hidden from 1 to 1000, --moves from 0 up"),
        ("questa è un {", "this is a {"),
        ("rete 64 -> {args.hidden} -> 10, {sum(p.numel() for p in network.parameters())} pesi, {args.moves} mosse",
         "network 64 -> {args.hidden} -> 10, {sum(p.numel() for p in network.parameters())} weights, {args.moves} moves"),
        ("  cifre studiate:    ", "  digits studied:    "),
        ("  cifre mai viste:   ", "  digits never seen: "),
        ("giuste su", "right out of"),
    ],
    "pytorch/04-weights-file": [
        ("Il file dei pesi.", "The weights file."),
        ("addestra la rete e salva i pesi", "train the network and save the weights"),
        ("guarda dentro il file", "look inside the file"),
        ("chiedi alla rete salvata la cifra N dell'esame (da 0 a 396)", "ask the saved network about digit N of the exam (0 to 396)"),
        ("addestrata e salvata: pytorch/out/", "trained and saved: en/pytorch/out/"),
        ("numeri   il primo è", "numbers   the first is"),
        ("in tutto {total} numeri: è tutto quello che la rete sa", "{total} numbers in all: that is everything the network knows"),
        ("--ask: da 0 a 396", "--ask: from 0 to 396"),
        ("<- la risposta", "<- the answer"),
        ("era un {", "it was a {"),
    ],
    "pytorch/05-writer": [
        ("Un piccolo modello che scrive.", "A small model that writes."),
        ("studia Pinocchio e salva i pesi", "study Pinocchio and save the weights"),
        ("TESTO", "TEXT"),
        ("che lettera viene dopo?", "which letter comes next?"),
        ("scrivi N lettere", "write N letters"),
        ("come comincia il testo", "how the text begins"),
        ("quanto osare", "how daring to be"),
        ("seme del caso", "seed of the dice"),
        ("--moves almeno 1, --temperature maggiore di 0, --write da 1 a 5000",
         "--moves at least 1, --temperature greater than 0, --write from 1 to 5000"),
        ("indovinate {100 * right:4.1f} su 100", "guessed {100 * right:4.1f} out of 100"),
        ("{len(text)} lettere, {len(letters)} diverse; {sum(p.numel() for p in model.parameters())} pesi; ",
         "{len(text)} letters, {len(letters)} different; {sum(p.numel() for p in model.parameters())} weights; "),
        ("lavora {'la scheda video' if device == 'cuda' else 'il processore'}",
         "running on the {'graphics card' if device == 'cuda' else 'processor'}"),
        ("l'esame: le pagine che non studia mai", "the exam: the pages it never studies"),
        ("secondi; pesi salvati in pytorch/out/", "seconds; weights saved in en/pytorch/out/"),
        ("il modello non conosce questi caratteri, nel libro non ci sono:", "the model does not know these characters, they are not in the book:"),
        ("dopo «{args.next}» secondo il modello viene:", "after “{args.next}” the model expects:"),
        ('"spazio"', '"space"'),
        ('"a capo"', '"newline"'),
    ],
}

# The data are shared: en/ sits one folder deeper. The only change that is not a sentence.
PATHS = [
    ("HERE.parent / \"data\"", "HERE.parents[2] / \"pytorch\" / \"data\""),
    ("Path(__file__).resolve().parents[1] / \"data\"", "Path(__file__).resolve().parents[3] / \"pytorch\" / \"data\""),
    ("writes pytorch/out/", "writes en/pytorch/out/"),
]

STAIRS_TITLE = "Due interruttori entrano in due neuroni del primo strato, che entrano in un neurone finale."
PICTURES = {
    "lessons/00-rule-by-hand/program-vs-model.svg": [
        ("A sinistra un programma: regola e dati entrano, escono le risposte. A destra un modello: dati e risposte entrano, esce la regola.",
         "On the left a program: rule and data go in, answers come out. On the right a model: data and answers go in, the rule comes out."),
        ("Un programma normale", "A normal program"), ("Un modello che impara", "A model that learns"),
        ("la regola la scrive una persona", "a person writes the rule"),
        ("la regola la trova il computer, dagli esempi", "the computer finds the rule, from the examples"),
        (">la regola<", ">the rule<"), (">i dati<", ">the data<"), (">le risposte<", ">the answers<"),
    ],
    "lessons/01-one-weight/walks.svg": [
        ("Le quattro camminate come punti, e due rette: quella del peso 0,5 passa sotto i punti, quella del peso 0,8 appena sopra.",
         "The four walks as dots, and two lines: the one for weight 0.5 passes below the dots, the one for weight 0.8 just above."),
        ("passi (migliaia)", "steps (thousands)"), (">chilometri<", ">kilometres<"),
        (">peso 0,5<", ">weight 0.5<"), (">peso 0,8<", ">weight 0.8<"), ("● le camminate vere", "● the real walks"),
    ],
    "lessons/03-valley/valley.svg": [
        ("La loss per ogni peso disegna una valle: alta ai lati, col fondo a 0,755.",
         "The loss of every weight draws a valley: high at the sides, with its bottom at 0.755."),
        (">peso<", ">weight<"), ("loss (quanto sbaglia)", "loss (how wrong it is)"), ("il fondo: 0,755", "the bottom: 0.755"),
    ],
    "lessons/08-neuron/neuron.svg": [
        ("Un neurone: ogni ingresso è moltiplicato per il suo peso, tutto viene sommato, si aggiunge il bias ed esce un numero.",
         "A neuron: each input is multiplied by its weight, everything is added up, the bias is added and one number comes out."),
        (">Un neurone<", ">A neuron<"), (">pizze<", ">pizzas<"), (">bibite<", ">drinks<"), ("× peso 1", "× weight 1"),
        ("× peso 2", "× weight 2"), (">somma<", ">sum<"), (">il conto<", ">the bill<"),
    ],
    "lessons/09-activation/sigmoid.svg": [
        ("La sigmoide: schiaccia qualunque somma fra 0 e 1. Somme molto negative danno quasi 0, molto positive quasi 1, zero dà 0,5.",
         "The sigmoid: it squashes any sum between 0 and 1. Very negative sums give almost 0, very positive ones almost 1, zero gives 0.5."),
        ("la somma del neurone", "the neuron's sum"), ("quello che esce", "what comes out"),
        ("molto negativa: quasi 0", "very negative: almost 0"), ("molto positiva: quasi 1", "very positive: almost 1"),
        ("somma 0: 0,5 (boh)", "sum 0: 0.5 (no idea)"),
    ],
    "lessons/10-layers/one-line.svg": [
        ("Tre riquadri con le quattro posizioni dei due interruttori. In serie e in parallelo una retta separa le accese dalle spente; nella luce delle scale no.",
         "Three panels with the four positions of the two switches. In series and in parallel one straight line separates on from off; for the staircase light it cannot."),
        (">in serie<", ">in series<"), (">in parallelo<", ">in parallel<"), (">luce delle scale<", ">staircase light<"),
        ("interruttore 1 →", "switch 1 →"), ("interruttore 2 →", "switch 2 →"), ("nessuna retta li separa", "no straight line separates them"),
        ("giallo = lampadina accesa, bianco = spenta. Un neurone solo sa tirare una retta sola.",
         "yellow = lamp on, white = off. A single neuron can draw only one straight line."),
    ],
    "lessons/10-layers/layers.svg": [
        (STAIRS_TITLE, "Two switches feed two neurons in the first layer, which feed one final neuron."),
        ("Tre neuroni, due strati", "Three neurons, two layers"), ("int. 1", "switch 1"), ("int. 2", "switch 2"),
        ("almeno uno?", "any closed?"), ("tutti e due?", "both closed?"), ("lampadina?", "lamp?"),
        (">ingressi<", ">inputs<"), (">primo strato<", ">first layer<"), (">secondo strato<", ">second layer<"),
    ],
    "lessons/13-backprop/backprop.svg": [
        (STAIRS_TITLE + " Una freccia va avanti per calcolare la risposta, una torna indietro per distribuire la colpa.",
         "Two switches feed two neurons in the first layer, which feed one final neuron. One arrow goes forward to compute the answer, one goes back to share out the blame."),
        ("La colpa torna indietro", "The blame goes backwards"), ("int. 1", "switch 1"), ("int. 2", "switch 2"),
        ("neurone A", "neuron A"), ("neurone B", "neuron B"), (">finale<", ">final<"),
        (">ingressi<", ">inputs<"), (">primo strato<", ">first layer<"), (">secondo strato<", ">second layer<"),
        ("avanti: si calcola la risposta", "forward: compute the answer"),
        ("indietro: si distribuisce la colpa dell'errore", "backward: share out the blame for the error"), (">errore<", ">error<"),
    ],
}
PICTURES["lessons/04-slope/slope.svg"] = [
    (" Due frecce mostrano da che parte scende il terreno.", " Two arrows show which way the ground goes down."),
    ("qui si scende a destra", "downhill is to the right"), ("qui si scende a sinistra", "downhill is to the left"),
    *PICTURES["lessons/03-valley/valley.svg"],
]


def skeleton(source):
    """The program with its sentences taken out: what must be the same in both languages."""
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if isinstance(node, ast.JoinedStr):
            node.values = [v for v in node.values if isinstance(v, ast.FormattedValue)]
        for name, value in ast.iter_fields(node):
            if isinstance(value, ast.Constant) and isinstance(value.value, str):
                setattr(node, name, ast.Constant(""))
            elif isinstance(value, list):
                setattr(node, name, [ast.Constant("") if isinstance(v, ast.Constant) and isinstance(v.value, str) else v for v in value])
    return ast.dump(tree)


def swap(text, pairs, where):
    for italian, english in pairs:
        if italian not in text:
            sys.exit(f"{where}: not found any more, fix the table in tools/english.py: {italian!r}")
        text = text.replace(italian, english)
    return text


def program(folder):
    source = (ROOT / folder / "lesson.py").read_text()
    result = swap(source, PROGRAMS[folder], folder)
    for italian, english in COMMON:
        result = result.replace(italian, english)
    if skeleton(result) != skeleton(source):
        sys.exit(f"{folder}: a translation changed the code, not only the sentences")
    for italian, english in PATHS:
        result = result.replace(italian, english)
    return result


def everything():
    files = {f"en/{folder}/lesson.py": program(folder) for folder in PROGRAMS}
    for name, pairs in PICTURES.items():
        files[f"en/{name}"] = swap((ROOT / name).read_text(), pairs, name)
    return files


def main():
    originals = {str(p.relative_to(ROOT)) for chapter in ("lessons", "pytorch") for p in ROOT.glob(f"{chapter}/*/*")
                 if p.name == "lesson.py" or p.suffix == ".svg"}
    missing = originals - {name.removeprefix("en/") for name in everything()}
    if missing:
        sys.exit(f"no English version in tools/english.py for: {', '.join(sorted(missing))}")
    stale = 0
    for name, content in everything().items():
        path = ROOT / name
        if path.exists() and path.read_text() == content:
            continue
        stale += 1
        if "--check" in sys.argv:
            print(f"not up to date: {name}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)
            print(f"written  {name}")
    if "--check" in sys.argv and stale:
        sys.exit("run: make english")
    print(f"{len(everything())} English files, {'all up to date' if not stale else str(stale) + ' written'}")


if __name__ == "__main__":
    main()
