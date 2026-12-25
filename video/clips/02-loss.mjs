import { makeClip, s } from "./lib.mjs";

export const scenes = [
    s("hello", "Inizio", "Il computer non può guardare le strisce a occhio. Gli serve un numero solo, che dica quanto sbaglia un peso",
        "The computer can't judge bars by eye. It needs a single number saying how wrong a weight is"),
    s("mistake", "L'idea", "Lo costruiamo in tre mosse. La prima: lo sbaglio di ogni camminata, cioè quello che dice il modello, meno la verità",
        "We build it in three moves. First: the mistake on each walk, what the model says minus the truth", a => a.text("Uno: lo sbaglio")),
    s("square", "", "La seconda: moltiplichiamo ogni sbaglio per sé stesso. Così diventa sempre positivo, e gli sbagli grandi pesano molto di più",
        "Second: we multiply each mistake by itself. It becomes always positive, and big mistakes count much more", a => a.text("Due: lo eleviamo")),
    s("mean", "", "La terza: facciamo la media. Quel numero si chiama loss. Più è basso, meglio è",
        "Third: we take the average. That number is called the loss. The lower, the better", a => a.text("Tre: facciamo la media")),
    s("one", "Passo 1", "Ecco i conti per il peso 0,5, una riga per camminata. Lo sbaglio, e accanto lo sbaglio al quadrato",
        "Here are the sums for the weight 0.5, one row per walk. The mistake, and next to it the mistake squared", a => a.press(1)),
    s("one-see", "", "In fondo c'è il voto: circa 1,96. Da solo non dice molto. Serve per confrontare",
        "At the bottom is the mark: about 1.96. On its own it says little. It is there to compare", a => a.mark(1, "= la loss")),
    s("two", "Passo 2", "Con il peso 0,8 la loss scende a 0,07: quasi trenta volte più bassa. Adesso il confronto lo può fare anche un computer",
        "With the weight 0.8 the loss drops to 0.07: almost thirty times lower. Now even a computer can compare", async a => { await a.press(2); await a.mark(2, "= la loss"); }),
    s("three", "Passo 3", "Con 0,7 viene un po' più alta, quasi 0,1. Quindi fra i due è meglio 0,8, e non serve più guardare a occhio",
        "With 0.7 it is a bit higher, almost 0.1. So of the two 0.8 is better, with no need to judge by eye", async a => { await a.press(3); await a.mark(3, "= la loss"); }),
    s("four", "Passo 4", "Provo 0,75, e la loss scende ancora. Ma non arriva a zero: le camminate non sono perfette, e un peso solo non può accontentarle tutte",
        "I try 0.75, and the loss drops again. But it never reaches zero: the walks are not perfect, and one weight can't please them all", async a => { await a.press(4, "--weight 0.75"); await a.mark(4, "= la loss"); }),
    s("end", "In breve", "Da qui in avanti addestrare vuol dire una cosa precisa: trovare il peso con la loss più bassa",
        "From here on, training means one precise thing: finding the weight with the lowest loss", a => a.heading("Cosa hai visto")),
];

export const { title, cues, setup, run } = makeClip("02-loss", "Lezione 02 · Quanto sbaglia? Un voto al peso", scenes);
