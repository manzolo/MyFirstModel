import { makeClip, s } from "./lib.mjs";

export const scenes = [
    s("hello", "Inizio", "Hai costruito una rete neurale a mano. Adesso puoi permetterti gli attrezzi di chi lo fa di mestiere",
        "You have built a neural network by hand. Now you can afford the tools the professionals use"),
    s("home", "", "Questo capitolo si fa sul proprio PC, dal terminale. Se vuoi solo guardare va bene: qui vedi quello che è uscito davvero sul nostro",
        "This chapter is done on your own PC, in the terminal. Just watching is fine too: here you see what really came out on ours", a => a.text("non gira dentro la pagina")),
    s("what", "L'idea", "PyTorch è una cassetta di attrezzi gratuita e aperta. Calcola da sola le pendenze, e può fare i conti sulla scheda video",
        "PyTorch is a free and open toolbox. It works out the slopes by itself, and can do the sums on the graphics card", a => a.text("è una libreria")),
    s("factory", "", "Il processore è un bravo artigiano: fa di tutto, poche cose per volta. La scheda video è una fabbrica, con migliaia di operai semplici",
        "The processor is a good craftsman: it does everything, a few things at a time. The graphics card is a factory, with thousands of simple workers", a => a.text("Perché proprio la scheda video")),
    s("install", "Si prepara", "Se hai già Python e la cartella del progetto, bastano due righe. La prima crea una stanza separata per gli attrezzi, la seconda ci mette dentro PyTorch",
        "If you already have Python and the project folder, two lines are enough. The first makes a separate room for the tools, the second puts PyTorch inside", a => a.code("pip install torch")),
    s("one", "Passo 1", "Una gara: due tabelle enormi da moltiplicare. Sul nostro PC la scheda video è più di trenta volte più veloce",
        "A race: two huge tables to multiply. On our PC the graphics card is over thirty times faster", a => a.expected(1, "volte più veloce")),
    s("two", "Passo 2", "Ma con due tabelle piccole vince il processore. Mettere in moto la fabbrica per così pochi numeri non conviene",
        "But with two small tables the processor wins. Starting up the factory for so few numbers is not worth it", a => a.expected(2, "volte più veloce")),
    s("end", "In breve", "Se la scheda video non ce l'hai, si fa tutto lo stesso, solo un po' più piano",
        "If you don't have a graphics card, everything still works, just a little slower", a => a.heading("Cosa hai visto")),
];

export const { title, cues, setup, run } = makeClip("pytorch-01-setup", "PyTorch 1 · L'officina", scenes, "pytorch/01-setup");
