# In casa, con PyTorch 4 · Il file dei pesi

Capitolo **In casa, con PyTorch** · [🎬 video](../../video/pytorch-04-weights-file.mp4) · [il codice](lesson.py)

## Dove siamo

Finora, a ogni «Esegui», il modello rinasceva da zero e si riaddestrava. Va bene per giocare, ma un modello vero costa mesi di
lavoro ai computer: si addestra **una volta** e poi si usa. Come si conserva quello che ha imparato?

## L'idea

Lo sai già dalla lezione 01: quello che un modello sa sta tutto nei suoi pesi. E i pesi sono numeri. Allora basta **scriverli in un
file**.

Quando leggi che qualcuno «ha pubblicato i pesi» di un modello, vuol dire questo: ha messo in rete quel file. Chi lo scarica
ricostruisce la rete con la stessa forma, ci versa dentro i numeri, e il modello funziona senza addestrare niente.

I numeri da soli però non bastano. Servono anche la **forma della rete** (quanti strati, quanti neuroni, quale attivazione) e il modo
in cui si preparano gli ingressi: qui ogni puntino va da 0 a 1, e chi usa il modello deve fare lo stesso.

## Proviamo

**Passo 1.** Addestriamo la rete delle cifre e salviamo i pesi.

```
.venv/bin/python pytorch/04-weights-file/lesson.py --train
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
addestrata e salvata: pytorch/out/digits.pt, 12 kB
```

Dodici kilobyte: meno di una foto piccola. Lì dentro c'è tutto quello che la rete ha imparato sulle cifre.
</details>

**Passo 2.** Guardiamo dentro il file.

```
.venv/bin/python pytorch/04-weights-file/lesson.py --look
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
  0.weight    32 x 64    2048 numeri   il primo è +0.0644
  0.bias      32           32 numeri   il primo è -0.2124
  2.weight    10 x 32     320 numeri   il primo è -2.1318
  2.bias      10           10 numeri   il primo è -0.6197
  in tutto 2410 numeri: è tutto quello che la rete sa
```

Numeri e basta. `0.weight` sono i pesi del primo strato: 32 neuroni, 64 ingressi ciascuno. Nessuna cifra, nessuna
immagine, nessuna regola scritta: solo 2410 manopole nella posizione giusta.
</details>

**Passo 3.** Usiamolo, **senza addestrare**: chiediamogli una cifra dell'esame. Attento al 7: è il **numero
dell'immagine**, non la cifra. Dentro l'immagine numero 7 c'è disegnato uno **zero**, ed è quello che deve rispondere.

```
.venv/bin/python pytorch/04-weights-file/lesson.py --ask 7
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
  |    ::%%**==    |
  |    %%@@%%@@..  |
  |  --@@::  --==  |
  |  ==%%    ::==  |
  |  --++    ::==  |
  |  ..%%    ==--  |
  |    %%##++@@..  |
  |    ..@@##--    |
  0   0.98  █████████████████████████████   <- la risposta
  1   0.00
  2   0.03  █
  3   0.00
  4   0.00
  5   0.02  █
  6   0.03  █
  7   0.00
  8   0.01
  9   0.00
  era un 0
```

Risponde subito. Ecco cosa succede ogni volta che si usa un modello già pronto. Prova altri numeri, da 0 a 396.
</details>

## Cosa hai visto

- Un modello addestrato è un file di numeri, più la forma della rete.
- Addestrare costa, usare costa pochissimo.

## Le parole nuove

- **File dei pesi**: i numeri imparati, salvati. Spesso ha estensione `.pt` o `.safetensors`.
- **Inferenza**: usare un modello già addestrato per avere una risposta.
- **Pesi aperti** (*open weights*): il file è pubblico. Un modello è aperto **del tutto** solo se ci sono anche il codice e i dati
  con cui è stato addestrato, come qui.

Una cautela: un file `.pt` preso da uno sconosciuto può contenere codice, non solo numeri. `weights_only=True` riduce molto il
rischio ma non lo azzera; il formato `.safetensors` è nato apposta per contenere numeri e basta. Qui apriamo solo file fatti da noi.

## Fatto quando…

Sai spiegare a qualcuno cosa vuol dire «hanno pubblicato i pesi».

← [3 · Le cifre scritte a mano](../03-digits/README.md) · → [5 · Un modello che scrive](../05-writer/README.md)
