import { makeClip, s } from "./lib.mjs";

export const scenes = [
    s("hello", "Inizio", "Finora gli esempi erano quattro, o sette. Adesso dati veri: quasi milleottocento cifre, scritte a mano da persone diverse",
        "So far we had four examples, or seven. Now real data: almost eighteen hundred digits, handwritten by different people"),
    s("picture", "L'idea", "Ogni cifra è un quadratino di otto puntini per otto. Ogni puntino diventa un numero, messi in fila sono sessantaquattro: gli ingressi",
        "Each digit is a little square of eight dots by eight. Each dot becomes a number, in a row they are sixty-four: the inputs", a => a.text("quadratino di 8")),
    s("ten", "", "In fondo ci sono dieci neuroni, uno per cifra. Ognuno dà il suo punteggio, e vince il più alto",
        "At the end there are ten neurons, one per digit. Each gives its score, and the highest wins", a => a.text("dieci neuroni finali")),
    s("target", "", "E la risposta giusta? Se è un tre, si chiede uno al neurone del tre, e zero a tutti gli altri. Il resto è come prima",
        "And the right answer? If it is a three, we ask the neuron of the three for one, and all the others for zero. The rest is as before", a => a.text("E come le diciamo")),
    s("exam", "", "E poi l'idea più importante: l'esame. Mettiamo da parte quasi quattrocento cifre, e non le usiamo mai per studiare",
        "Then the most important idea: the exam. We set aside almost four hundred digits, and never use them for studying", a => a.text("E c'è un'idea nuova")),
    s("one", "Passo 1", "Prima si guardano i dati. Questo si riconosce, altri si fatica anche a occhio",
        "First we look at the data. This one is easy to recognize, others are hard even by eye", a => a.expected(1, "questa è")),
    s("two", "Passo 2", "Senza studiare ne indovina una su dieci: sta tirando a caso",
        "Without studying it gets one in ten: it is guessing at random", a => a.expected(2, "mai viste")),
    s("three", "Passo 3", "Dopo tremila mosse ne riconosce più di 96 su 100, fra quelle che non ha mai visto",
        "After three thousand moves it recognizes over 96 in 100, among those it has never seen", a => a.expected(3, "mai viste")),
    s("four", "Passo 4", "Se studia solo cinquanta cifre, su quelle è perfetta. Ma all'esame scende a 80 su 100: in buona parte le ha imparate a memoria",
        "If it studies only fifty digits, it is perfect on those. But at the exam it drops to 80 in 100: to a large extent it learned them by heart", a => a.expected(4, "studiate", "mai viste")),
    s("end", "In breve", "Per questo il voto che conta è sempre quello dell'esame, su esempi tenuti da parte",
        "That is why the mark that counts is always the exam's, on examples kept aside", a => a.heading("Cosa hai visto")),
];

export const { title, cues, setup, run } = makeClip("pytorch-03-digits", "PyTorch 3 · Le cifre scritte a mano", scenes, "pytorch/03-digits");
