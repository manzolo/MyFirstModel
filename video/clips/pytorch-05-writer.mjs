import { makeClip, s } from "./lib.mjs";

export const scenes = [
    s("hello", "Inizio", "Eccoci. Oggi costruiamo un modello che scrive, e lo costruiamo coi pezzi che hai già",
        "Here we are. Today we build a model that writes, and we build it with the pieces you already have"),
    s("question", "L'idea", "Tutto sta in una domanda sola: date le ultime sedici lettere, qual è la prossima?",
        "It all comes down to one question: given the last sixteen letters, which one is next?", a => a.code("date le ultime 16 lettere")),
    s("free", "", "Gli esempi sono gratis: ogni libro ne è pieno. Noi usiamo Pinocchio, più di duecentomila esempi",
        "The examples are free: every book is full of them. We use Pinocchio, over two hundred thousand examples", a => a.text("E gli esempi con la risposta giusta")),
    s("one", "Passo 1", "Va a scuola. All'inizio indovina una lettera su cento, alla fine quasi una su due, su pagine che non ha mai visto",
        "It goes to school. At first it guesses one letter in a hundred, in the end almost one in two, on pages it has never seen", a => a.expected(1, "mossa      0", "mossa   2400")),
    s("time", "", "Ci vogliono pochi secondi, e i pesi stanno in un file più piccolo di una foto",
        "It takes a few seconds, and the weights fit in a file smaller than a photo", a => a.expected(1, "secondi; pesi")),
    s("two", "Passo 2", "Gli chiedo: il povero buratti, e poi? È quasi sicuro: enne. Ha letto burattino tante volte",
        "I ask: il povero buratti, and then? It is almost sure: N. It has read burattino, puppet, many times", a => a.expected(2, "  n  ")),
    s("three", "Passo 3", "E adesso scrive, una lettera alla volta. Non ha senso, ma sembra italiano. Nessuno gli ha spiegato cos'è una parola",
        "And now it writes, one letter at a time. It makes no sense, but it looks like Italian. Nobody told it what a word is", a => a.expected(3)),
    s("four", "Passo 4", "Questa manopola si chiama temperatura: quanto osa quando sceglie. Con troppo coraggio diventa un pasticcio",
        "This knob is called temperature: how daring it is when choosing. With too much courage it becomes a mess", a => a.expected(4)),
    s("missing", "Cosa manca", "I modelli grandi fanno lo stesso mestiere, indovinare il pezzo dopo. Ma vedono molte più pagine, e hanno miliardi di pesi",
        "The large models do the same job, guessing the next piece. But they see many more pages, and have billions of weights", a => a.heading("Cosa gli manca")),
    s("end", "In breve", "All'inizio avevi un numero solo, che contava i passi. Questo ne ha più di duecentomila, scrive, e l'hai fatto tu",
        "You started from a single number, counting steps. This one has over two hundred thousand, it writes, and you made it", a => a.heading("Cosa hai visto")),
];

export const { title, cues, setup, run } = makeClip("pytorch-05-writer", "PyTorch 5 · Un modello che scrive", scenes, "pytorch/05-writer");
