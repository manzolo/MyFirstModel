import { makeClip, s } from "./lib.mjs";

export const scenes = [
    s("hello", "Inizio", "Nella lezione scorsa c'era un pezzetto di pendenza, fissato da me. Ma quanto deve essere grande quel pezzetto?",
        "In the last lesson there was a little piece of the slope, fixed by me. But how big should that piece be?"),
    s("name", "L'idea", "Quel numero si chiama learning rate. Il segno meno decide il verso della mossa, il learning rate decide quanto è lunga",
        "That number is called the learning rate. The minus sign decides the direction of the move, the learning rate how long it is", a => a.text("Quel numero si chiama learning rate")),
    s("three-cases", "", "Troppo piccolo, e si va a passettini da formica. Troppo grande, e a ogni passo si salta dall'altra parte della valle",
        "Too small, and we creep along like an ant. Too big, and every step jumps to the other side of the valley", a => a.text("Troppo piccolo")),
    s("one", "Passo 1", "Quello buono lo conosciamo già: 0,01. In poche mosse è sul fondo",
        "The good one we already know: 0.01. In a few moves it is at the bottom", async a => { await a.press(1); await a.mark(1, "arrivato sul fondo"); }),
    s("two", "Passo 2", "Dieci volte più piccolo. Dopo venti mosse è solo a metà strada o poco più. Non è sbagliato: è lento",
        "Ten times smaller. After twenty moves it is only a little past half way. It is not wrong: it is slow", async a => { await a.press(2); await a.mark(2, "mossa   20", "non è ancora"); }),
    s("three", "Passo 3", "Adesso 0,04, quattro volte quello buono. Guarda i pesi: saltano da una parte all'altra, sempre più lontano",
        "Now 0.04, four times the good one. Look at the weights: they jump from side to side, further and further away", a => a.press(3)),
    s("three-see", "", "La loss invece di scendere sale, e non si ferma più. Si dice che l'addestramento diverge",
        "Instead of going down the loss goes up, and never stops. We say the training diverges", a => a.mark(3, "mossa    8", "la loss è salita")),
    s("four", "Passo 4", "Con 0,03 siamo vicini al confine: salta da una parte all'altra, ma ogni volta un po' meno, e piano piano scende",
        "With 0.03 we are close to the edge: it jumps from side to side, but a bit less each time, and slowly goes down", async a => { await a.press(4); await a.mark(4, "mossa    1 ", "mossa    2 ", "mossa   12"); }),
    s("end", "In breve", "Il learning rate buono cambia da un problema all'altro, e di solito si trova provando. È la prima cosa da guardare quando un addestramento non va",
        "The right learning rate changes from problem to problem, and is usually found by trying. It is the first thing to check when training fails", a => a.heading("Cosa hai visto")),
];

export const { title, cues, setup, run } = makeClip("06-learning-rate", "Lezione 06 · La lunghezza della mossa", scenes);
