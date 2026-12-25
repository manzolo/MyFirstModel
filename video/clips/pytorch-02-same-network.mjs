import { makeClip, s } from "./lib.mjs";

export const scenes = [
    s("hello", "Inizio", "Prima di costruire cose nuove, rifacciamo la rete della luce delle scale. Così si vede che PyTorch non fa magie",
        "Before building new things, we redo the stairs light network. That way you see PyTorch does no magic"),
    s("circle", "L'idea", "Ecco l'addestramento. È il solito cerchio: il modello e la loss, le pendenze, la mossa",
        "Here is the training. It is the usual circle: the model and the loss, the slopes, the move", a => a.code("loss.backward()")),
    s("backward", "", "Questa parola, backward, è tutta la nostra lezione tredici: la colpa che torna indietro, strato per strato",
        "This word, backward, is our whole lesson thirteen: the blame going back, layer by layer", a => a.text("tutta la nostra lezione 13")),
    s("layers", "", "La rete si descrive elencando gli strati: due neuroni, poi uno, ognuno con la sua sigmoide",
        "The network is described by listing its layers: two neurons, then one, each with its sigmoid", a => a.code("Sequential")),
    s("one", "Passo 1", "Il controllo che conta. A sinistra le pendenze del nostro codice, a destra le sue. Sono uguali, fino all'ultima cifra",
        "The check that matters. On the left the slopes from our code, on the right its own. They are equal, to the last digit", a => a.expected(1, "stesse pendenze")),
    s("two", "Passo 2", "La addestriamo, con la stessa partenza e le stesse mosse. E risponde come la nostra",
        "We train it, with the same start and the same moves. And it answers like ours", a => a.expected(2, "0.9", "0.02")),
    s("three", "Passo 3", "E con la partenza sfortunata si blocca anche lui, nello stesso punto. L'attrezzo è migliore, ma il paesaggio è lo stesso",
        "And with the unlucky start it gets stuck too, in the same place. The tool is better, but the landscape is the same", a => a.expected(3, "0.50")),
    s("end", "In breve", "Quello che prima erano cinquanta righe adesso sono dieci. Ma tu sai cosa c'è sotto",
        "What used to be fifty lines is now ten. But you know what lies underneath", a => a.heading("Cosa hai visto")),
];

export const { title, cues, setup, run } = makeClip("pytorch-02-same-network", "PyTorch 2 · La stessa rete", scenes, "pytorch/02-same-network");
