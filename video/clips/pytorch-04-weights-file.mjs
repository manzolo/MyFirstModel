import { makeClip, s } from "./lib.mjs";

export const scenes = [
    s("hello", "Inizio", "Hai mai sentito dire: hanno pubblicato i pesi del modello? Oggi vediamo cosa vuol dire, e lo facciamo anche noi",
        "Have you ever heard: they have released the model's weights? Today we see what it means, and we do it too"),
    s("idea", "L'idea", "Quello che un modello sa sta tutto nei suoi pesi, e i pesi sono numeri. Allora basta scriverli in un file",
        "Everything a model knows is in its weights, and weights are numbers. So we just write them to a file", a => a.text("Lo sai già dalla lezione 01")),
    s("shape", "", "Chi ha il file ricostruisce la rete con la stessa forma, ci versa dentro i numeri, e il modello funziona subito",
        "Whoever has the file rebuilds the network with the same shape, pours in the numbers, and the model works at once", a => a.text("ha pubblicato i pesi")),
    s("one", "Passo 1", "Addestriamo la rete delle cifre e salviamo. Dodici kilobyte: meno di una foto piccola",
        "We train the digits network and save. Twelve kilobytes: less than a small photo", a => a.expected(1, "salvata")),
    s("two", "Passo 2", "Guardiamoci dentro. Quattro tabelle di numeri, 2410 in tutto. Nessuna immagine, nessuna regola scritta",
        "Let's look inside. Four tables of numbers, 2410 in all. No pictures, no written rules", a => a.expected(2, "in tutto")),
    s("three", "Passo 3", "Adesso lo usiamo senza addestrare. Scelgo l'immagine numero sette. Attento: sette è il numero dell'immagine, dentro è disegnato uno zero",
        "Now we use it without training. I pick picture number seven. Careful: seven is the number of the picture, inside there is a zero", a => a.text("Attento al 7")),
    s("three-see", "", "E il modello risponde subito: zero", "And the model answers at once: zero", a => a.expected(3, "la risposta")),
    s("end", "In breve", "Addestrare costa, usare costa pochissimo. E un modello è aperto del tutto solo se ci sono anche il codice e i dati, come qui",
        "Training is costly, using costs very little. And a model is fully open only if the code and the data are there too, as here", a => a.text("Pesi aperti")),
];

export const { title, cues, setup, run } = makeClip("pytorch-04-weights-file", "PyTorch 4 · Il file dei pesi", scenes, "pytorch/04-weights-file");
