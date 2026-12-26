import { makeClip, s } from "./lib.mjs";

export const scenes = [
    s("hello", "Inizio", "Il nostro metodo funziona, ma è lento: per ogni peso bisogna rifare il conto due volte. Oggi troviamo le pendenze senza tentativi",
        "Our method works, but it is slow: for every weight we redo the sum twice. Today we find the slopes without trial and error"),
    s("question", "L'idea", "La domanda è sempre quella, una per ogni peso: se lo aumento di un pelo, di quanto cambia la loss?",
        "The question is always the same, once per weight: if I increase it by a hair, how much does the loss change?", a => a.text("La domanda è sempre quella")),
    s("chain", "", "Ma il peso non tocca la loss direttamente. Cambia la somma, che cambia la risposta, che cambia la loss",
        "But the weight does not touch the loss directly. It changes the sum, which changes the answer, which changes the loss", a => a.code("peso → somma")),
    s("gears", "", "È una fila di ingranaggi. Si trova quanto conta ognuno, e si moltiplica. Partendo dal fondo, all'indietro",
        "It is a row of gears. We find how much each one counts, and multiply. Starting from the end, backwards", a => a.text("È una fila di ingranaggi")),
    s("stage-one", "", "Prima tappa: dalla loss alla risposta. È il doppio dello sbaglio, diviso quattro, perché la loss è la media di quattro esempi. Fa circa 0,32",
        "First stage: from the loss to the answer. It is twice the mistake, divided by four, because the loss averages four examples. That makes about 0.32", a => a.text("Tappa 1: dalla loss")),
    s("stage-two", "", "Seconda tappa: la sigmoide. In questo punto la sua pendenza è circa 0,23. Si moltiplica, e resta circa 0,07",
        "Second stage: the sigmoid. At this point its slope is about 0.23. We multiply, and about 0.07 is left", a => a.text("Tappa 2: attraverso")),
    s("stage-three", "", "Terza tappa: si moltiplica per l'ingresso. Il primo interruttore vale uno, e passa tutto. Il secondo vale zero: quel peso qui non conta",
        "Third stage: we multiply by the input. The first switch is one, and everything gets through. The second is zero: here that weight does not count", a => a.text("Tappa 3: dalla somma")),
    s("name", "", "Il numero che torna indietro lo chiamiamo colpa. Non è una torta da dividere: ogni peso riceve il suo numero, col suo segno",
        "The number that travels back we call blame. It is not a cake to share out: each weight gets its own number, with its own sign", a => a.text("lo chiameremo colpa")),
    s("one", "Passo 1", "Ecco lo stesso conto fatto dal programma. All'andata la risposta è 0,65, e doveva essere zero",
        "Here is the same calculation done by the program. On the way out the answer is 0.65, and it should have been zero", async a => { await a.press(1); await a.mark(1, "risposta ="); }),
    s("one-see", "", "Al ritorno 0,32, poi 0,07. Arriva intera al peso 1, e intera anche al bias. Al peso 2 arriva zero: il suo interruttore era aperto",
        "On the way back 0.32, then 0.07. It arrives in full at weight 1, and in full at the bias too. Weight 2 gets zero: its switch was open", a => a.mark(1, "tappa 1", "tappa 2", "al peso 1", "al peso 2", "al bias")),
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
