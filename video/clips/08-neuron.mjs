import { makeClip, s } from "./lib.mjs";

export const scenes = [
    s("hello", "Inizio", "Oggi costruiamo il mattone di tutte le reti neurali: il neurone. E scoprirai che lo conosci già quasi tutto",
        "Today we build the brick of every neural network: the neuron. And you will find you already know most of it"),
    s("receipts", "L'idea", "La pizzeria vende anche le bibite. Sugli scontrini ora ci sono due quantità, e un totale solo",
        "The pizzeria sells drinks too. The receipts now have two quantities, and a single total", a => a.table(1)),
    s("rule", "", "La regola si allunga: ogni ingresso ha il suo peso. Si moltiplica, si somma tutto, e si aggiunge il bias",
        "The rule gets longer: each input has its own weight. Multiply, add everything up, and add the bias", a => a.code("peso1")),
    s("picture", "", "Questa cosa qui è un neurone. Gli ingressi arrivano da sinistra, ognuno col suo peso, e a destra esce un numero solo",
        "This thing here is a neuron. Inputs come in from the left, each with its weight, and a single number comes out on the right", a => a.picture(1)),
    s("one", "Passo 1", "Lo addestriamo con sette scontrini. Parte da zero, e si muovono insieme tre numeri: due prezzi e la consegna",
        "We train it with seven receipts. It starts from zero, and three numbers move together: two prices and the delivery", async a => { await a.press(1); await a.mark(1, "mossa     0", "mossa   500"); }),
    s("one-see", "", "Pizza sette euro, bibita due e cinquanta, consegna tre. Il modello vedeva solo il totale, eppure ha separato i tre prezzi",
        "Pizza seven euros, drink two fifty, delivery three. It separated the prices, though it only saw the totals", a => a.mark(1, "per il modello")),
    s("two", "Passo 2", "Ora la prova che conta: sei pizze e tre bibite, un ordine che non ha mai visto",
        "Now the test that matters: six pizzas and three drinks, an order it has never seen", a => a.press(2)),
    s("two-see", "", "Dice 52 euro e 50. Facciamo il conto noi: 42 di pizze, 7 e 50 di bibite, 3 di consegna. Giusto",
        "It says 52.50 euros. Let's do the sum: 42 for pizzas, 7.50 for drinks, 3 for delivery. Correct", a => a.mark(2, "ordine mai visto")),
    s("three", "Passo 3", "Con trenta mosse soltanto dice 53 euro. È vicino, ma i prezzi non sono ancora quelli giusti",
        "With only thirty moves it says 53 euros. It is close, but the prices are not right yet", async a => { await a.press(3); await a.mark(3, "per il modello", "ordine mai visto"); }),
    s("end", "In breve", "Rispondere bene a casi nuovi si chiama generalizzare. Non succede da solo: va sempre controllato, con esempi tenuti da parte",
        "Answering new cases well is called generalizing. It does not happen by itself: always check it, with examples kept aside", a => a.heading("Cosa hai visto")),
];

export const { title, cues, setup, run } = makeClip("08-neuron", "Lezione 08 · Il neurone", scenes);
