import { makeClip, s } from "./lib.mjs";

export const scenes = [
    s("hello", "Inizio", "Oggi incontriamo un problema che un neurone solo non può risolvere. E lo risolviamo mettendone tre insieme",
        "Today we meet a problem a single neuron cannot solve. And we solve it by putting three together"),
    s("stairs", "L'idea", "È la luce delle scale. Un interruttore in fondo, uno in cima: la lampadina è accesa quando sono in posizioni diverse",
        "It is the light on the stairs. One switch at the bottom, one at the top: the bulb is on when they are in different positions", a => a.table(1)),
    s("dots", "", "Disegniamo le quattro combinazioni. Attento, non è la valle: qui i due lati sono i due interruttori",
        "Let's draw the four combinations. Careful, this is not the valley: here the two sides are the two switches", a => a.picture(1)),
    s("line", "", "Se la somma è positiva, la sigmoide supera 0,5, e leggiamo sì. Se è negativa resta sotto, e leggiamo no. Il confine, dove la somma fa zero, è una riga dritta",
        "If the sum is positive, the sigmoid goes above 0.5, and we read yes. If negative it stays below, and we read no. The border, where the sum is zero, is a straight line", a => a.text("Da dove viene la riga")),
    s("no-line", "", "Ma nel terzo riquadro nessuna riga dritta separa i punti accesi da quelli spenti",
        "But in the third box no straight line separates the lit dots from the dark ones", a => a.picture(1)),
    s("split", "", "Un elettricista lo direbbe a pezzi: è accesa se almeno uno è chiuso, ma non tutti e due",
        "An electrician would say it in pieces: it is on if at least one is closed, but not both", a => a.text("Come lo risolverebbe un elettricista")),
    s("layers", "", "Allora servono tre neuroni. Due rispondono alle due domande, il terzo ascolta i primi due. Sono due strati: una rete neurale",
        "So we need three neurons. Two answer the two questions, the third listens to the first two. Two layers: a neural network", a => a.picture(2)),
    s("one", "Passo 1", "Prima il neurone da solo, dopo duemila mosse. Risponde 0,50 a tutto. È il suo modo di dire: boh",
        "First the neuron alone, after two thousand moves. It answers 0.50 to everything. Its way of saying: no idea", async a => { await a.press(1); await a.mark(1, "0.50"); }),
    s("two", "Passo 2", "Ora i tre neuroni, coi pesi scelti da me. Tutte e quattro le risposte sono giuste",
        "Now the three neurons, with weights chosen by me. All four answers are right", async a => { await a.press(2); await a.mark(2, "0.99", "0.01"); }),
    s("three", "Passo 3", "Guardiamoci dentro. La prima colonna risponde ad almeno uno, la seconda a tutti e due",
        "Let's look inside. The first column answers at least one, the second answers both", a => a.press(3)),
    s("three-see", "", "Nell'ultima riga sono sì tutte e due, e il neurone finale dice spenta. È proprio il ragionamento dell'elettricista",
        "In the last row both say yes, and the final neuron says off. It is exactly the electrician's reasoning", a => a.mark(3, "1  1 ")),
    s("end", "In breve", "Ogni strato prepara le risposte per quello dopo. Però questi pesi li ho scelti io. Nella prossima lezione li trova la rete",
        "Each layer prepares answers for the next one. But I chose these weights. In the next lesson the network finds them", a => a.heading("Cosa hai visto")),
];

export const { title, cues, setup, run } = makeClip("10-layers", "Lezione 10 · Un neurone non basta", scenes);
