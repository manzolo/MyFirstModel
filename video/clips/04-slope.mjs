import { makeClip, s } from "./lib.mjs";

export const scenes = [
    s("hello", "Inizio", "Come si arriva in fondo a una valle, se non la si vede tutta?",
        "How do you reach the bottom of a valley, if you can't see all of it?"),
    s("fog", "L'idea", "Immagina di essere in montagna, di notte, nella nebbia. Il fondovalle non lo vedi, ma sotto i piedi senti da che parte scende",
        "Imagine being on a mountain, at night, in the fog. You can't see the valley floor, but under your feet you feel which way is down", a => a.text("Immagina di essere in montagna")),
    s("nudge", "", "Coi numeri si fa uguale. Sposto il peso di un pelo a sinistra, poi di un pelo a destra, e guardo dove la loss è più bassa",
        "With numbers it is the same. I move the weight a hair to the left, then a hair to the right, and see where the loss is lower", a => a.text("Coi numeri si fa uguale")),
    s("picture", "", "Il risultato si chiama pendenza. Risponde sempre alla stessa domanda: se aumento il peso, la loss sale o scende?",
        "The result is called the slope. It always answers the same question: if I increase the weight, does the loss go up or down?", a => a.text("La pendenza è un numero che risponde")),
    s("minus", "", "Attento al segno meno. Non vuol dire: diminuisci il peso. Vuol dire che la loss scende, se il peso aumenta",
        "Watch the minus sign. It does not mean: decrease the weight. It means that the loss drops, if the weight grows", a => a.text("Il segno meno, quindi")),
    s("one", "Passo 1", "Metto i piedi sul peso 0,5. A destra la loss è un po' più bassa",
        "I put my feet on the weight 0.5. To the right the loss is a little lower", async a => { await a.press(1); await a.mark(1, "un pelo a destra"); }),
    s("one-see", "", "Il peso è aumentato, e la loss è scesa: la pendenza è negativa, meno 15. È la strada giusta, quindi il peso deve crescere",
        "The weight grew, and the loss dropped: the slope is negative, minus 15. It is the right way, so the weight must grow", a => a.mark(1, "pendenza", "deve crescere")),
    s("two", "Passo 2", "Adesso dall'altra parte della valle, sul peso 1. Se il peso aumenta, la loss sale. Il segno è più, e il peso deve calare",
        "Now the other side of the valley, on the weight 1. If the weight grows, the loss rises. The sign is plus, and the weight must shrink", async a => { await a.press(2); await a.mark(2, "pendenza", "deve calare"); }),
    s("rule", "", "La regola è una sola: il peso va dalla parte opposta al segno",
        "There is just one rule: the weight goes the opposite way to the sign", a => a.mark(2, "pendenza")),
    s("three", "Passo 3", "Vicino al fondo, sul peso 0,7, la pendenza è meno 3. Il peso deve ancora crescere, ma il terreno è quasi piatto",
        "Near the bottom, on the weight 0.7, the slope is minus 3. The weight must still grow, but the ground is almost flat", async a => { await a.press(3); await a.mark(3, "pendenza"); }),
    s("four", "Passo 4", "E proprio sul fondo la pendenza è zero. Siamo arrivati",
        "And right at the bottom the slope is zero. We have arrived", async a => { await a.press(4); await a.mark(4, "pendenza", "sul fondo"); }),
    s("end", "In breve", "Con due conti soli sappiamo da che parte andare, senza provare tutta la valle. Manca una cosa: muoversi davvero",
        "With just two sums we know which way to go, without trying the whole valley. One thing is missing: actually moving", a => a.heading("Cosa hai visto")),
];

export const { title, cues, setup, run } = makeClip("04-slope", "Lezione 04 · La pendenza", scenes);
