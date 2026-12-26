import { makeClip, s } from "./lib.mjs";

export const scenes = [
    s("hello", "Inizio", "Fin qui hai guardato costruire. Adesso tocca a te: questo è un banco di lavoro, e i pezzi li scegli tu",
        "So far you have watched the building. Now it is your turn: this is a workbench, and you choose the pieces"),
    s("circle", "L'idea", "Ogni addestramento è un cerchio di quattro pezzi: il modello, la loss, la pendenza e la mossa",
        "Every training is a circle of four pieces: the model, the loss, the slope and the move", a => a.text("quattro pezzi in cerchio")),
    s("task", "", "Il problema è quello della pizzeria: ritrovare sette euro a pizza e tre di consegna. Per ogni buco hai tre pezzi, e uno solo va bene",
        "The problem is the pizzeria one: recover seven euros a pizza and three for delivery. For each hole you have three pieces, and only one fits", a => a.text("E si ricomincia dal primo")),
    s("one", "Passo 1", "Ecco i pezzi sul banco. Se vuoi provarci da solo, ferma il video qui",
        "Here are the pieces on the bench. If you want to try by yourself, pause the video here", a => a.press(1)),
    s("two", "Passo 2", "Parto da 1, 1, 1, 1. Alcuni pezzi sono giusti, altri no, e insieme fanno esplodere l'addestramento. Controlliamoli uno alla volta",
        "I start from 1, 1, 1, 1. Some pieces are right, others are not, and together they blow up the training. Let's check them one at a time", async a => { await a.press(2); await a.mark(2, "esploso"); }),
    s("model", "", "Il modello: tre pizze costano tre volte una pizza, più la consegna. Quindi una moltiplicazione, più il bias. Pezzo due",
        "The model: three pizzas cost three times one pizza, plus delivery. So a multiplication, plus the bias. Piece two", async a => { await a.press(2, "--choices 2111"); await a.mark(2, "buco 1"); }),
    s("slope", "", "La loss era già giusta: la media degli sbagli al quadrato. La pendenza invece è una differenza: destra meno sinistra. Pezzo tre",
        "The loss was already right: the average of the squared mistakes. The slope, though, is a difference: right minus left. Piece three", async a => { await a.press(2, "--choices 2131"); await a.mark(2, "buco 3"); }),
    s("works", "", "Anche la mossa era giusta: contro la pendenza. E adesso funziona: sette euro a pizza, tre di consegna",
        "The move was right too: against the slope. And now it works: seven euros a pizza, three for delivery", a => a.mark(2, "funziona")),
    s("three", "Passo 3", "Rompiamolo apposta. Cambio solo un segno nella mossa, e i pesi corrono in salita, fino a esplodere",
        "Let's break it on purpose. I change just one sign in the move, and the weights run uphill, until they explode", async a => { await a.press(3); await a.mark(3, "buco 4", "esploso"); }),
    s("four", "Passo 4", "Questo guasto è più subdolo: un modello senza bias. Non esplode, gira tranquillo, ma sbaglia di un paio di euro",
        "This fault is sneakier: a model without a bias. It does not explode, it runs quietly, but it is off by a couple of euros", async a => { await a.press(4); await a.mark(4, "non ha imparato"); }),
    s("end", "In breve", "Modello, loss, pendenza, mossa. Con questi quattro pezzi si costruisce un peso solo, e anche un modello che scrive",
        "Model, loss, slope, move. With these four pieces you build a single weight, and also a model that writes", a => a.heading("Fine del capitolo Muro")),
];

export const { title, cues, setup, run } = makeClip("14-workbench", "Lezione 14 · Rimonta tu i pezzi", scenes);
