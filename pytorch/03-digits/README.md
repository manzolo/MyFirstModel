# In casa, con PyTorch 3 · Le cifre scritte a mano, e l'esame

Capitolo **In casa, con PyTorch** · [🎬 video](../../video/pytorch-03-digits.mp4) · [il codice](lesson.py)

## Dove siamo

Finora i nostri esempi erano quattro, o sette. Adesso dati veri: quasi 1800 cifre scritte a mano da persone diverse. Nella
lezione 00 dicevamo che nessuno sa scrivere la regola per riconoscere un gatto. Neanche per riconoscere un 5.

## L'idea

Ogni cifra è un quadratino di 8 × 8 puntini. Ogni puntino diventa un numero fra 0 e 1, che dice quanto è scuro. Si leggono una riga
dopo l'altra, come un libro, e si mettono in fila: **64 numeri**. Sono i 64 ingressi: per la rete un'immagine è solo questo.

La rete è come quella delle scale, più grande: 64 ingressi, 32 neuroni nel primo strato, e **dieci neuroni finali**, uno per ogni
cifra. Ognuno dà il suo punteggio («per me è un 3», «per me è un 8») e vince il più alto.

E come le diciamo qual è la risposta giusta? Con dieci numeri, uno per neurone, nell'ordine delle cifre: 0, 1, 2,
3… Per un 3 sono `0 0 0 1 0 0 0 0 0 0` (l'1 è al quarto posto, perché si comincia dallo zero): si chiede al
neurone del 3 di avvicinarsi a 1, e agli altri nove di stare vicini a 0. La loss è la solita: la media degli sbagli al
quadrato, su tutte e dieci le risposte. La loss serve a correggere i pesi; a noi, per capire come va, interessa un conto più semplice:
**quante ne indovina su cento**.

E c'è un'idea nuova, la più importante del capitolo: **l'esame**. Se uno studente vede in anticipo le domande dell'esame, il
voto non dice se ha capito: può averle imparate a memoria. Con le reti è uguale. Perciò mettiamo da parte 397 cifre e non le
usiamo **mai** per correggere i pesi. Alla fine il voto che conta è quello.

## Proviamo

**Passo 1.** Guardiamo i dati. Sempre, prima di tutto.

```
.venv/bin/python pytorch/03-digits/lesson.py --show 3
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
questa è un 6
  |      **%%      |
  |    ==%%**..    |
  |    @@....      |
  |  ..%%          |
  |  ::%%  --**..  |
  |  ..@@%%##**##  |
  |    **@@::--%%  |
  |      ++@@%%++  |
questa è un 5
  |    **@@@@%%    |
  |  ::@@%%**==    |
  |  %%@@==        |
  |  ##@@@@%%..    |
  |  ..==++@@--    |
  |      ..@@--    |
  |    --##@@..    |
  |    ##@@--      |
questa è un 5
  |  ..--**##      |
  |  %%%%**--      |
  |  **--          |
  |  **%%####--    |
  |  ..==--==%%==  |
  |          --##  |
  |    ....  ****  |
  |    --@@@@%%    |
```

Pochi puntini, e qualche cifra si riconosce a fatica anche a occhio.
</details>

**Passo 2.** Una rete che non ha studiato: zero mosse.

```
.venv/bin/python pytorch/03-digits/lesson.py --moves 0
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
rete 64 -> 32 -> 10, 2410 pesi, 0 mosse
  cifre studiate:     140 giuste su 1400   (10.0%)
  cifre mai viste:     41 giuste su  397   (10.3%)
```

Una su dieci: tira a indovinare. È il punto di partenza con cui confrontare tutto il resto.
</details>

**Passo 3.** Ora 3000 mosse su 1400 cifre.

```
.venv/bin/python pytorch/03-digits/lesson.py
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
rete 64 -> 32 -> 10, 2410 pesi, 3000 mosse
  cifre studiate:    1368 giuste su 1400   (97.7%)
  cifre mai viste:    382 giuste su  397   (96.2%)
```

Più di 96 su 100 giuste, su cifre che non ha mai visto. Nessuno le ha spiegato com'è fatto un 5.
</details>

**Passo 4.** E se le diamo solo 50 cifre da studiare?

```
.venv/bin/python pytorch/03-digits/lesson.py --examples 50
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
rete 64 -> 32 -> 10, 2410 pesi, 3000 mosse
  cifre studiate:      50 giuste su   50   (100.0%)
  cifre mai viste:    317 giuste su  397   (79.8%)
```

Guarda la differenza: 100% su quelle studiate, circa 80% all'esame. Qualcosa di vero lo ha capito
(tirando a caso farebbe 10), ma una buona parte l'ha imparata **a memoria**. Se avessimo guardato solo la prima riga avremmo
creduto a un modello perfetto.
</details>

## Cosa hai visto

- Un'immagine, per una rete, è un elenco di numeri.
- Il voto che conta si dà su esempi mai usati per studiare.
- Con pochi esempi la rete impara molto a memoria, e all'esame si vede. Più dati, di solito, aiutano più di ogni trucco.

## Le parole nuove

- **Dati di addestramento** e **dati di test** (*training set*, *test set*): quelli su cui si studia e quelli dell'esame.
- **Overfitting**: imparare a memoria gli esempi e andare male su quelli nuovi.
- **Accuratezza**: quante risposte giuste su cento.

## Fatto quando…

Sai spiegare perché nel passo 4 il «100%», da solo, non basta per dire che il modello è bravo.

Le cifre vengono dalla raccolta *Optical Recognition of Handwritten Digits* (E. Alpaydin, C. Kaynak, UCI Machine Learning
Repository, licenza CC BY 4.0), nella versione distribuita con scikit-learn.

← [2 · La stessa rete](../02-same-network/README.md) · → [4 · Il file dei pesi](../04-weights-file/README.md)
