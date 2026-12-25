import { makeClip, s } from "./lib.mjs";

export const scenes = [
    s("hello", "Inizio", "Adesso abbiamo un voto per ogni peso. Che forma ha, se li proviamo tutti in fila?",
        "Now we have a mark for every weight. What shape does it make, if we try them all in a row?"),
    s("picture", "L'idea", "Ha la forma di una valle. Ai lati la loss è alta, in mezzo c'è un fondo. Il peso che cerchiamo è quello sul fondo",
        "It is shaped like a valley. The loss is high at the sides, and there is a bottom in the middle. The weight we want is at the bottom", a => a.picture(1)),
    s("one", "Passo 1", "Proviamo sedici pesi, da zero a 1,5. Ogni riga è un peso, e la striscia è la sua loss",
        "Let's try sixteen weights, from zero to 1.5. Each row is a weight, and the bar is its loss", a => a.press(1)),
    s("one-see", "", "Le strisce si accorciano, poi si allungano di nuovo: è la valle, messa di lato. Il fondo è vicino a 0,8",
        "The bars get shorter, then longer again: it is the valley, on its side. The bottom is near 0.8", a => a.mark(1, "il più basso")),
    s("two", "Passo 2", "Ingrandisco il fondo: da 0,7 a 0,8, a passi più piccoli",
        "I zoom in on the bottom: from 0.7 to 0.8, in smaller steps", async a => { await a.press(2); await a.mark(2, "il più basso"); }),
    s("three", "Passo 3", "E ancora di più. Eccolo: 0,755. È il peso migliore per queste quattro camminate",
        "And closer still. There it is: 0.755. It is the best weight for these four walks", async a => { await a.press(3); await a.mark(3, "il più basso"); }),
    s("problem", "", "Allora abbiamo finito? No. Provare tutto funziona solo perché il peso è uno",
        "So are we done? No. Trying everything only works because there is a single weight", a => a.step(4)),
    s("four", "Passo 4", "Con tre pesi, sedici valori per ognuno, i tentativi diventano già più di quattromila",
        "With three weights, sixteen values each, the attempts are already over four thousand", async a => { await a.press(4); await a.mark(4, "tentativi"); }),
    s("many", "", "Con dieci pesi sono più di mille miliardi. E i modelli veri di pesi ne hanno miliardi",
        "With ten weights they are over a million million. And real models have billions of weights", async a => { await a.press(4, "--how-many 10"); await a.mark(4, "tentativi"); }),
    s("end", "In breve", "Serve un modo per scendere al fondo senza vedere tutta la valle. È la prossima lezione",
        "We need a way down to the bottom without seeing the whole valley. That is the next lesson", a => a.heading("Cosa hai visto")),
];

export const { title, cues, setup, run } = makeClip("03-valley", "Lezione 03 · La valle", scenes);
