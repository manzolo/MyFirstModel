import { makeClip, s } from "./lib.mjs";

export const scenes = [
    s("hello", "Inizio", "Nella lezione scorsa la regola l'avevamo scritta noi. Adesso facciamo finta di non sapere quanto è lungo un passo",
        "Last time we wrote the rule ourselves. Now let's pretend we don't know how long a step is"),
    s("thousands", "L'idea", "Prima una comodità: contiamo i passi a migliaia. Scriviamo 4 per dire quattromila passi",
        "First, a convenience: we count steps in thousands. We write 4 to mean four thousand steps", a => a.text("contiamo i passi a migliaia")),
    s("hole", "", "Poi scriviamo la regola lasciando un buco, al posto del numero che non conosciamo",
        "Then we write the rule leaving a hole where the unknown number goes", a => a.code("chilometri = ?")),
    s("weight", "", "Quel buco è una manopola da girare. Si chiama peso. La regola col buco è il nostro primo modello",
        "That hole is a knob we can turn. It is called a weight. The rule with the hole is our first model", a => a.text("Quel punto interrogativo")),
    s("picture", "", "I punti sono le quattro camminate vere. Le rette sono quello che dice il modello, con due pesi diversi",
        "The dots are the four real walks. The lines are what the model says, with two different weights", a => a.picture(1)),
    s("one", "Passo 1", "Proviamo il peso 0,5. Per ogni camminata ci sono due strisce: la verità, e quello che dice il modello",
        "Let's try the weight 0.5. Each walk has two bars: the truth, and what the model says", a => a.press(1)),
    s("one-see", "", "Il modello sta sempre sotto. Sull'ultima camminata sbaglia di oltre due chilometri. Il peso è troppo piccolo",
        "The model is always short. On the last walk it is off by over two kilometres. The weight is too small", a => a.mark(1, "sbaglia di -2.10")),
    s("two", "Passo 2", "Giro la manopola su 0,8. Adesso le strisce quasi coincidono, ma il modello va un po' troppo lungo",
        "I turn the knob to 0.8. Now the bars almost match, but the model goes a little too far", async a => { await a.press(2); await a.mark(2, "sbaglia di"); }),
    s("three", "Passo 3", "Con 0,7 torna un po' troppo corto. Il numero buono sta lì in mezzo, fra 0,7 e 0,8",
        "With 0.7 it is a little short again. The good number is in between, from 0.7 to 0.8", async a => { await a.press(3); await a.mark(3, "sbaglia di"); }),
    s("end", "In breve", "Funziona, ma siamo noi a guardare e a decidere. Per farlo fare al computer serve un voto: un numero che dica quanto sbaglia il peso",
        "It works, but we are the ones looking and deciding. For the computer to do it we need a mark: a number saying how wrong the weight is", a => a.heading("Cosa hai visto")),
];

export const { title, cues, setup, run } = makeClip("01-one-weight", "Lezione 01 · Una regola con un buco", scenes);
