import { makeClip, s } from "./lib.mjs";

export const scenes = [
    s("hello", "Inizio", "Adesso leviamo le mani. I pesi della rete non li scelgo più io: li trova lei, partendo dagli esempi",
        "Now we take our hands off. I no longer choose the network's weights: it finds them, from the examples"),
    s("nine", "L'idea", "Le manopole sono nove: tre per ognuno dei primi due neuroni, e tre per quello finale. Il metodo è sempre lo stesso",
        "There are nine knobs: three for each of the first two neurons, and three for the final one. The method is still the same", a => a.text("Contiamo le manopole")),
    s("random", "", "Cambia solo la partenza. Se i neuroni partissero uguali resterebbero uguali per sempre. Allora i pesi si tirano a caso",
        "Only the start changes. If the neurons began equal, they would stay equal forever. So the weights are drawn at random", a => a.text("C'è una sola novità")),
    s("one", "Passo 1", "Tremila mosse. All'inizio la loss sembra ferma, poi crolla: la rete ha trovato la strada",
        "Three thousand moves. At first the loss seems stuck, then it collapses: the network has found the way", async a => { await a.press(1); await a.mark(1, "mossa   500", "mossa  1000"); }),
    s("one-see", "", "Le risposte sono giuste, come prima. Dentro però si è organizzata a modo suo: le domande dei neuroni non le abbiamo scelte noi",
        "The answers are right, as before. But inside it organised itself in its own way: we did not choose the neurons' questions", a => a.mark(1, "ha imparato")),
    s("two", "Passo 2", "Cambio il seme, cioè la partenza a caso. Stavolta non ce la fa: due risposte su quattro restano a 0,50",
        "I change the seed, that is the random start. This time it fails: two answers out of four stay at 0.50", async a => { await a.press(2); await a.mark(2, " 0.50", "non ha imparato"); }),
    s("land", "", "Con tante manopole il paesaggio non è più una valle sola. Ci sono altipiani e conche, e da certe partenze ci si finisce dentro",
        "With many knobs the landscape is no longer a single valley. There are plateaus and hollows, and from some starts you end up in one", a => a.text("Stavolta non ce la fa")),
    s("three", "Passo 3", "Un rimedio è una rete un po' più grande: un neurone in più nel primo strato. E impara",
        "One remedy is a slightly bigger network: one more neuron in the first layer. And it learns", async a => { await a.press(3); await a.mark(3, "ha imparato"); }),
    s("four", "Passo 4", "Ultima prova: togliamo l'attivazione. Torna a rispondere 0,50 a tutto, come un neurone solo",
        "Last test: we remove the activation. It goes back to answering 0.50 to everything, like a single neuron", async a => { await a.press(4); await a.mark(4, " 0.50"); }),
    s("end", "In breve", "Senza attivazione tanti strati valgono come uno. È lei che rende utile metterli in fila",
        "Without activation many layers are worth just one. It is what makes stacking them useful", a => a.heading("Cosa hai visto")),
];

export const { title, cues, setup, run } = makeClip("11-learning-layers", "Lezione 11 · La rete impara da sola", scenes);
