# In casa, con PyTorch 1 · L'officina

Capitolo **In casa, con PyTorch** · [🎬 video](../../video/pytorch-01-setup.mp4) · [il codice](lesson.py)

## Dove siamo

Nel capitolo Muro hai costruito una rete neurale con le sole mani: pesi, loss, backpropagation, tutto scritto riga per riga.
Adesso sai cosa c'è sotto il cofano, e puoi permetterti di usare gli attrezzi di chi lo fa di mestiere.

Questo capitolo è diverso dagli altri: **non gira dentro la pagina**, si fa sul proprio PC, dal terminale. Se non puoi o non
vuoi farlo, seguilo leggendo: ogni riquadro «Cosa dovresti vedere» contiene quello che è uscito davvero sul nostro PC.

## L'idea

**PyTorch** è una libreria: una cassetta di attrezzi già pronti, gratuita e aperta, per costruire reti neurali con Python. Fa
due cose che noi abbiamo fatto a mano:

- calcola da sola tutte le pendenze (la backpropagation della lezione 13);
- può fare i conti sulla **scheda video**, se c'è e se il programma glielo chiede.

Perché proprio la scheda video? Una rete è fatta di moltiplicazioni e somme, tantissime e tutte uguali. Il processore è un
bravo artigiano: fa di tutto, poche cose per volta. La scheda video è una fabbrica con migliaia di operai semplici: per i
videogiochi colorano milioni di puntini insieme, qui fanno milioni di moltiplicazioni insieme.

Non è obbligatoria: tutto il capitolo funziona anche col solo processore. La useremo per questa gara e per l'ultima
lezione; le reti piccole delle altre stanno benissimo sul processore.

## Prepariamo l'officina

**Se guardi soltanto, salta pure alla gara qui sotto**: non devi installare niente.

Se invece vuoi provare, servono due cose: Python già installato, e la cartella di questo progetto (`MyFirstModel`) sul tuo PC. I
comandi si scrivono nel **terminale**, la finestra dove al posto dei pulsanti si scrive. E si scrivono stando dentro
`MyFirstModel`, quella che contiene `lessons` e `pytorch`: è la «cartella del repo».

Si fa una volta sola, dalla cartella del repo. Il primo comando crea una stanza separata per gli attrezzi (si chiama
**ambiente virtuale**, sta nella cartella `.venv`), così non si tocca niente del resto del PC. Il secondo ci mette dentro
PyTorch: sono alcuni gigabyte, serve un po' di pazienza.

```
python3 -m venv .venv
.venv/bin/pip install torch numpy
```

Su Windows si apre PowerShell nella cartella del repo e i due comandi sono questi; nei passi dopo si scrive
`.venv\Scripts\python` al posto di `.venv/bin/python`.

```
py -m venv .venv
.venv\Scripts\python -m pip install torch numpy
```

Se un giorno vuoi togliere tutto, basta cancellare la cartella `.venv`.

## Proviamo

**Passo 1.** Una gara: moltiplicare due tabelle enormi di numeri, prima col processore e poi con la scheda video.

```
.venv/bin/python pytorch/01-setup/lesson.py
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
PyTorch 2.16.0+cu132
moltiplico due tabelle da 6000 x 6000 numeri
  processore:       608.19 millesimi di secondo
  scheda video:      18.71 millesimi di secondo
                 (NVIDIA GeForce RTX 3080 Ti)
  la scheda video è 32.5 volte più veloce
```

I tuoi tempi saranno diversi: dipendono dal PC. Se non hai una scheda video adatta, il programma lo dice e va
avanti lo stesso.
</details>

**Passo 2.** La stessa gara con due tabelle piccolissime.

```
.venv/bin/python pytorch/01-setup/lesson.py --size 10
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
PyTorch 2.16.0+cu132
moltiplico due tabelle da 10 x 10 numeri
  processore:         0.00 millesimi di secondo
  scheda video:       0.04 millesimi di secondo
                 (NVIDIA GeForce RTX 3080 Ti)
  qui il processore è 9.2 volte più veloce
```

Stavolta vince il processore. Mettere in moto la fabbrica per cento numeri costa più che farli a mano.
</details>

## Cosa hai visto

- PyTorch è installato, in una stanza tutta sua.
- La scheda video è velocissima sui conti grandi, e non serve a niente su quelli piccoli.

## Le parole nuove

- **PyTorch**: libreria aperta per costruire e addestrare reti neurali.
- **Libreria**: codice già scritto da altri, che si usa nei propri programmi.
- **GPU**: la scheda video. Fa moltissimi conti semplici tutti insieme.
- **Ambiente virtuale** (*venv*): una cartella con gli attrezzi di un progetto, separata dal resto del PC.

## Fatto quando…

Il passo 1 stampa la versione di PyTorch e almeno un tempo.

← [Lezione 14](../../lessons/14-workbench/README.md) · → [2 · La stessa rete](../02-same-network/README.md)
