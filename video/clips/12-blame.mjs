import { makeClip, s } from "./lib.mjs";

export const scenes = [
    s("hello", "Inizio", "Il nostro metodo funziona, ma è lento: per ogni peso bisogna rifare il conto due volte. Oggi troviamo le pendenze senza tentativi",
        "Our method works, but it is slow: for every weight we redo the sum twice. Today we find the slopes without trial and error"),
    s("question", "L'idea", "La domanda è da officina. Il neurone ha sbagliato: di chi è la colpa? Di quale peso, e quanta?",
        "It is a workshop question. The neuron got it wrong: whose fault is it? Which weight, and how much?", a => a.text("Torniamo al neurone")),
    s("back", "", "Si risponde camminando all'indietro, dall'errore verso i pesi. Ci sono tre tappe",
        "We answer by walking backwards, from the error to the weights. There are three stages", a => a.text("Si risponde camminando")),
    s("stage-one", "", "Prima tappa. La loss è un quadrato, e la pendenza di un quadrato è il doppio del numero. Quindi si parte da due volte lo sbaglio",
        "First stage. The loss is a square, and the slope of a square is twice the number. So we start from twice the mistake", a => a.text("Tappa 1: dalla loss")),
    s("stage-two", "", "Seconda tappa: si attraversa la sigmoide. Dove la curva è piatta, la colpa passa appena. Dove è ripida, ne passa di più",
        "Second stage: we go through the sigmoid. Where the curve is flat, little blame gets through. Where it is steep, more does", a => a.text("Tappa 2: attraverso")),
    s("stage-three", "", "Terza tappa: ogni peso prende la colpa in proporzione al suo ingresso. Se l'ingresso era zero, quel peso non c'entra",
        "Third stage: each weight takes blame in proportion to its input. If the input was zero, that weight is not involved", a => a.text("Tappa 3: dalla somma")),
    s("one", "Passo 1", "Vediamolo coi numeri, su un esempio solo. All'andata la risposta è 0,65, e doveva essere zero",
        "Let's see it with numbers, on one example. On the way out the answer is 0.65, and it should have been zero", async a => { await a.press(1); await a.mark(1, "risposta ="); }),
    s("one-see", "", "Al ritorno la colpa è 0,32, dopo la sigmoide 0,07. Va tutta al peso 1 e al bias. Al peso 2 niente: il suo interruttore era aperto",
        "On the way back the blame is 0.32, after the sigmoid 0.07. It all goes to weight 1 and the bias. Weight 2 gets nothing: its switch was open", a => a.mark(1, "tappa 1", "tappa 2", "al peso 1", "al peso 2", "al bias")),
    s("two", "Passo 2", "Ora il controllo, su tutti e quattro gli esempi. Le due colonne sono uguali. Ma i calcoli sono 24 contro 4",
        "Now the check, on all four examples. The two columns are the same. But the calculations are 24 against 4", async a => { await a.press(2); await a.mark(2, "peso 1", "peso 2", "bias", "calcoli"); }),
    s("three", "Passo 3", "Addestriamo con la formula: ottomila calcoli, e le risposte sono giuste",
        "Let's train with the formula: eight thousand calculations, and the answers are right", async a => { await a.press(3); await a.mark(3, "addestramento: "); }),
    s("four", "Passo 4", "Lo stesso addestramento a tentativi ne vuole quarantottomila. E il divario cresce con il numero dei pesi",
        "The same training by trial and error takes forty-eight thousand. And the gap grows with the number of weights", async a => { await a.press(4); await a.mark(4, "addestramento: "); }),
    s("end", "In breve", "Se vuoi portarti via una cosa sola: la colpa torna indietro, tappa per tappa, e a ogni tappa si moltiplica",
        "If you take away one thing: the blame travels back, stage by stage, and at each stage it is multiplied", a => a.heading("Cosa hai visto")),
];

export const { title, cues, setup, run } = makeClip("12-blame", "Lezione 12 · La colpa torna indietro", scenes);
