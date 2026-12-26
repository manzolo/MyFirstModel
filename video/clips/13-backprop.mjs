import { makeClip, s } from "./lib.mjs";

export const scenes = [
    s("hello", "Inizio", "Sappiamo far tornare la colpa indietro dentro un neurone. Adesso la facciamo tornare attraverso una rete intera",
        "We know how to send the blame back through one neuron. Now we send it back through a whole network"),
    s("forward", "L'idea", "La rete lavora in due tempi. In avanti: gli interruttori entrano, passano per il primo strato, ed esce la risposta",
        "The network works in two stages. Forward: the switches go in, pass through the first layer, and the answer comes out", a => a.text("In avanti.")),
    s("backward", "", "Poi all'indietro. Il neurone finale prende la sua colpa, e la passa a quelli che ha ascoltato",
        "Then backward. The final neuron takes its blame, and passes it to those it listened to", a => a.picture(1)),
    s("share", "", "Quanta ne passa? Si moltiplica per il peso che li collega. Se è vicino a zero, quasi niente. Se è negativo, la colpa cambia segno",
        "How much does it pass? We multiply by the weight joining them. If it is near zero, almost nothing. If it is negative, the blame changes sign", a => a.text("Poi la tappa nuova")),
    s("numbers", "", "Un esempio: colpa 0,04, peso meno 2. Fa meno 0,08. Poi c'è la sigmoide di quel neurone, e resta meno 0,02",
        "An example: blame 0.04, weight minus 2. That makes minus 0.08. Then comes that neuron's sigmoid, and minus 0.02 is left", a => a.text("Coi numeri.")),
    s("name", "", "Si chiama backpropagation. Un giro in avanti, uno indietro, e si hanno tutte le pendenze insieme",
        "It is called backpropagation. One trip forward, one trip back, and you have all the slopes at once", a => a.text("Si chiama backpropagation")),
    s("one", "Passo 1", "Prima il controllo. Ecco le nove pendenze, a tentativi e con la backpropagation: coincidono",
        "First the check. Here are the nine slopes, by trial and by backpropagation: they match", async a => { await a.press(1); await a.mark(1, "differenza più grande"); }),
    s("one-see", "", "Ma a tentativi la rete è stata calcolata 72 volte, con la backpropagation 4",
        "But by trial the network was calculated 72 times, with backpropagation 4", a => a.mark(1, "calcoli della rete")),
    s("two", "Passo 2", "Addestriamo la rete della luce delle scale: impara, con dodicimila calcoli",
        "Let's train the stairs light network: it learns, with twelve thousand calculations", async a => { await a.press(2); await a.mark(2, "addestramento: "); }),
    s("three", "Passo 3", "A tentativi dà lo stesso risultato, ma i calcoli diventano duecentosedicimila",
        "By trial the result is the same, but the calculations become two hundred and sixteen thousand", async a => { await a.press(3); await a.mark(3, "addestramento: "); }),
    s("four", "Passo 4", "Proviamo una rete più grande: i pesi adesso sono trentatré. Ogni giro fa più conti, perché la rete è più grande, ma i giri sono ancora dodicimila",
        "Now a bigger network, 33 weights. Each trip does more sums, because the network is bigger, but the trips are still twelve thousand", async a => { await a.press(4); await a.mark(4, "33 pesi", "addestramento: "); }),
    s("five", "Passo 5", "A tentativi, invece, si aspetta. Sono quasi ottocentomila",
        "By trial, instead, we wait. They are almost eight hundred thousand", async a => { await a.press(5); await a.mark(5, "addestramento: "); await a.wait(3000); }),
    s("end", "In breve", "Con miliardi di pesi, a tentativi non si finirebbe mai. È per questo che le reti grandi si possono addestrare",
        "With billions of weights, trial and error would never end. This is why large networks can be trained at all", a => a.heading("Cosa hai visto")),
];

export const { title, cues, setup, run } = makeClip("13-backprop", "Lezione 13 · La backpropagation", scenes);
