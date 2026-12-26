import { makeClip, s } from "./lib.mjs";

export const scenes = [
    s("hello", "Inizio", "Questa è la lezione in cui il computer comincia a imparare da solo",
        "This is the lesson where the computer starts learning on its own"),
    s("idea", "L'idea", "Siamo ancora nella nebbia. Senti la pendenza, fai un passo in discesa. Risenti la pendenza, un altro passo. E così fino al fondo",
        "We are still in the fog. Feel the slope, take a step down. Feel it again, another step. And so on to the bottom", a => a.text("Nella nebbia")),
    s("move", "", "In numeri è una riga sola: il peso nuovo è il peso vecchio, meno un pezzetto della pendenza",
        "In numbers it is a single line: the new weight is the old weight, minus a little piece of the slope", a => a.code("peso nuovo = peso vecchio")),
    s("by-hand", "", "Facciamo la prima mossa a mano. Il peso è zero, la pendenza è meno 45. Un centesimo di quella fa meno 0,45",
        "Let's make the first move by hand. The weight is zero, the slope is minus 45. One hundredth of that is minus 0.45", a => a.text("Facciamo la prima mossa a mano")),
    s("by-hand-see", "", "Togliere meno 0,45 è come aggiungere 0,45, come quando ti tolgono un debito. Quindi il peso cresce, e la loss scende",
        "Taking away minus 0.45 is like adding 0.45, as when someone takes a debt off you. So the weight grows, and the loss drops", a => a.code("peso nuovo = 0")),
    s("gift", "", "Dove è ripido le mosse sono lunghe, vicino al fondo si accorciano da sole. Ripetere questa mossa è l'addestramento",
        "Where it is steep the moves are long, near the bottom they get shorter by themselves. Repeating this move is training", a => a.text("E c'è un regalo")),
    s("one", "Passo 1", "Partiamo dal peso zero, il modello che non sa niente. Venti mosse",
        "We start from weight zero, the model that knows nothing. Twenty moves", async a => { await a.press(1); await a.mark(1, "mossa   0"); }),
    s("one-see", "", "Dopo una mossa è a 0,45. Dopo otto è già a 0,75. Alla fine arriva a 0,755: lo stesso numero trovato provandoli tutti",
        "After one move it is at 0.45. After eight, already at 0.75. In the end it reaches 0.755: the same number we found by trying them all", a => a.mark(1, "mossa   1 ", "mossa   8 ", "mossa  20")),
    s("two", "Passo 2", "E se partiamo dall'altra parte? Da 1,5 il peso scende, invece di salire, e arriva nello stesso posto",
        "And if we start from the other side? From 1.5 the weight goes down instead of up, and reaches the same place", async a => { await a.press(2); await a.mark(2, "mossa   0", "mossa  20"); }),
    s("three", "Passo 3", "Con cinque mosse soltanto si ferma a 0,747: vicino, ma non arrivato. Addestrare di più vuol dire fare più mosse",
        "With only five moves it stops at 0.747: close, but not there. Training more means making more moves", async a => { await a.press(3); await a.mark(3, "mossa   5"); }),
    s("again", "", "Attenzione: ogni volta che premi Esegui si riparte da capo. Il programma non ricorda i pesi della volta prima",
        "Careful: every time you press Run it starts over. The program does not remember the weights from last time", a => a.text("ogni volta che premi Esegui")),
    s("end", "In breve", "Nessuno ha scritto 0,755 nel programma. L'ha trovato lui, da quattro esempi. Questo è un modello addestrato",
        "Nobody wrote 0.755 in the program. It found it, from four examples. This is a trained model", a => a.heading("Cosa hai visto")),
];

export const { title, cues, setup, run } = makeClip("05-training", "Lezione 05 · L'addestramento", scenes);
