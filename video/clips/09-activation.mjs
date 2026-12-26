import { makeClip, s } from "./lib.mjs";

export const scenes = [
    s("hello", "Inizio", "Finora il modello rispondeva con una quantità. Ma tante domande vogliono un sì o un no. È un gatto? È spam?",
        "So far the model answered with a quantity. But many questions want a yes or a no. Is it a cat? Is it spam?"),
    s("circuit", "L'idea", "Prendiamo il caso più semplice: due interruttori in serie e una lampadina. Si accende solo se sono chiusi tutti e due",
        "Take the simplest case: two switches in series and a light bulb. It lights up only if both are closed", a => a.table(1)),
    s("want", "", "Ci fa comodo una risposta sempre fra zero e uno: vicino a uno vuol dire sì, vicino a zero vuol dire no",
        "We would like an answer always between zero and one: close to one means yes, close to zero means no", a => a.text("Se diamo questi esempi")),
    s("sigmoid", "", "Allora dopo la somma mettiamo questa curva, la sigmoide. Schiaccia qualunque numero fra zero e uno",
        "So after the sum we put this curve, the sigmoid. It squashes any number between zero and one", a => a.picture(1)),
    s("name", "", "Una funzione messa all'uscita del neurone si chiama funzione di attivazione. Ora il neurone è completo",
        "A function placed at the neuron's output is called an activation function. Now the neuron is complete", a => a.text("funzione di attivazione")),
    s("one", "Passo 1", "Prima senza. Il neurone risponde anche meno 0,25. E lo 0,25 non è un no convinto",
        "First without it. The neuron even answers minus 0.25. And 0.25 is not a firm no", async a => { await a.press(1); await a.mark(1, "0  0 ", "0  1 ", "1  0 "); }),
    s("two", "Passo 2", "Ora mettiamo la sigmoide, e addestriamo il neurone da capo. 0,93 quando sono chiusi tutti e due, quasi zero negli altri casi",
        "Now we add the sigmoid, and train the neuron from scratch. 0.93 when both are closed, almost zero otherwise", async a => { await a.press(2); await a.mark(2, "1  1 "); }),
    s("two-see", "", "Guarda i pesi. Un interruttore solo vale 5 e mezzo, meno 8,3 di bias: la somma è negativa, spento. Due insieme la superano: acceso",
        "Look at the weights. One switch alone is worth 5.5, minus 8.3 of bias: the sum is negative, off. Two together get past it: on", a => a.mark(2, "w = [")),
    s("score", "", "Attenzione: è un punteggio, non una certezza. Un modello può dire 0,99 e sbagliare",
        "Careful: it is a score, not a certainty. A model can say 0.99 and be wrong", a => a.text("un punteggio, non una garanzia")),
    s("three", "Passo 3", "Stesso neurone, altri esempi: gli interruttori in parallelo, dove ne basta uno. Impara anche questo, con pesi diversi",
        "Same neuron, other examples: switches in parallel, where one is enough. It learns this too, with different weights", async a => { await a.press(3); await a.mark(3, "0  1 ", "1  0 ", "1  1 "); }),
    s("end", "In breve", "Il programma non è cambiato, sono cambiati gli esempi e quindi i pesi. Quello che un modello sa sta tutto nei pesi",
        "The program did not change, the examples did, and so did the weights. Everything a model knows is in its weights", a => a.heading("Cosa hai visto")),
];

export const { title, cues, setup, run } = makeClip("09-activation", "Lezione 09 · Sì o no: l'attivazione", scenes);
