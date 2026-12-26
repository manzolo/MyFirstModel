import { makeClip, s } from "./lib.mjs";

export const scenes = [
    s("hello", "Inizio", "Finora il modello aveva una manopola sola. Adesso ne aggiungiamo un'altra, e per capire perché serve andiamo in pizzeria",
        "So far the model had a single knob. Now we add another one, and to see why we need it we go to a pizzeria"),
    s("receipts", "L'idea", "Abbiamo quattro scontrini: quante pizze, e quanto si è pagato. Una pizza dieci euro, due pizze diciassette",
        "We have four receipts: how many pizzas, and how much was paid. One pizza ten euros, two pizzas seventeen", a => a.table(1)),
    s("why", "", "Due pizze non costano il doppio di una. C'è qualcosa che si paga comunque: la consegna. Con un peso solo non si può dire",
        "Two pizzas do not cost twice as much as one. There is something you always pay: the delivery. A single weight can't express it", a => a.text("Vogliamo un modello che")),
    s("bias", "", "Allora la regola prende un secondo buco. Il peso è il prezzo di una pizza, e il numero fisso che si aggiunge alla fine si chiama bias",
        "So the rule gets a second hole. The weight is the price of a pizza, and the fixed number added at the end is called the bias", a => a.code("pagato = peso")),
    s("how", "", "Si addestra come prima. Muovo una manopola tenendo ferma l'altra, e trovo la sua pendenza. Poi si spostano tutte e due",
        "Training works as before. I move one knob while the other stays still, and find its slope. Then both are shifted", a => a.text("Esattamente come prima")),
    s("one", "Passo 1", "Prima proviamo senza bias, e si vede subito il problema. La loss si ferma a 2, e non scende più",
        "First without the bias, to see the trouble. The loss stops at 2, and never drops further", async a => { await a.press(1); await a.mark(1, "loss =    2.0192"); }),
    s("two", "Passo 2", "Ora con tutte e due le manopole. La loss scende quasi a zero",
        "Now with both knobs. The loss drops almost to zero", async a => { await a.press(2); await a.mark(2, "mossa   300"); }),
    s("two-see", "", "E il modello ha ritrovato il listino: sette euro a pizza, tre di consegna. Nessuno glielo aveva detto",
        "And the model has recovered the price list: seven euros a pizza, three for delivery. Nobody had told it", a => a.mark(2, "per il modello")),
    s("three", "Passo 3", "Con venti mosse soltanto i conti quasi tornano, ma per lui la consegna costa due euro e quaranta. Il bias arriva per ultimo",
        "With only twenty moves the sums are almost right already, but it thinks delivery costs 2.40. The bias is the slowest to arrive", async a => { await a.press(3); await a.mark(3, "per il modello"); }),
    s("end", "In breve", "Se un modello non può esprimere la regola giusta, addestrarlo di più non serve. Bisogna dargli il pezzo che manca",
        "If a model can't express the right rule, more training won't help. You have to give it the missing piece", a => a.heading("Cosa hai visto")),
];

export const { title, cues, setup, run } = makeClip("07-bias", "Lezione 07 · Due manopole: il peso e il bias", scenes);
