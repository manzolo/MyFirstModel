# Lezione 01 · L'errore, in un numero solo

Capitolo **Argilla** · 🎬 video: non ancora girato · file: [`lesson.py`](lesson.py)

## Perché ci serve

Nella lezione 00 sceglievi il peso guardando quattro righe. Un computer non «guarda»: gli serve **un numero
solo** che dica quanto il modello sta sbagliando. Più è piccolo, meglio è.

## L'idea

Per ogni camminata prendiamo lo sbaglio (risposta del modello meno risposta vera), lo **eleviamo al quadrato**
e facciamo la **media**.

Perché il quadrato? Per due motivi. Uno sbaglio di −0,5 e uno di +0,5 sono ugualmente sbagli: senza quadrato
si cancellerebbero a vicenda e il modello sembrerebbe perfetto. E uno sbaglio grosso pesa molto più di tanti
piccoli, che è quello che vogliamo.

Quel numero si chiama **loss**. Se disegni la loss per tutti i pesi possibili viene una **valle**: alta ai
lati, bassa in un punto. Addestrare un modello vuol dire scendere in fondo a quella valle.

## Lo scriviamo

Al file della lezione 00 aggiungiamo questo:

```python
def loss(w, data=WALKS):
    total = 0.0
    for x, y in data:
        error = predict(w, x) - y
        total += error * error
    return total / len(data)
```

Riga per riga: per ogni camminata calcolo lo sbaglio, lo moltiplico per sé stesso (cioè lo elevo al quadrato), sommo; alla fine divido
per quante sono.

## Lo proviamo

**Passo 1.** La loss del peso 0,5.

```
python3 lessons/01-loss/lesson.py
```

<details><summary>Atteso</summary>

```
w = 0.5  loss = 1.9575
```

Si rifà a mano: gli sbagli erano −0,5 −1,1 −1,4 −2,1; i quadrati 0,25 1,21 1,96 4,41; la somma 7,83; diviso
quattro, 1,9575.
</details>

**Passo 2.** Scommessa: la loss di 0,8 sarà più alta o più bassa? Di quanto?

```
python3 lessons/01-loss/lesson.py --w 0.8
```

<details><summary>Atteso</summary>

```
w = 0.8  loss = 0.0675
```

Trenta volte più bassa. Adesso «0,8 è meglio di 0,5» non è un'impressione: è 0,0675 contro 1,9575.
</details>

**Passo 3.** Guarda tutta la valle in un colpo.

```
python3 lessons/01-loss/lesson.py --scan
```

<details><summary>Atteso</summary>

```
  w = 0.0  loss =  17.108  ##################################
  w = 0.1  loss =  12.878  ##########################
  w = 0.2  loss =   9.248  ##################
  w = 0.3  loss =   6.218  ############
  w = 0.4  loss =   3.787  ########
  w = 0.5  loss =   1.958  ####
  w = 0.6  loss =   0.728  #
  w = 0.7  loss =   0.098  
  w = 0.8  loss =   0.068  
  w = 0.9  loss =   0.638  #
  w = 1.0  loss =   1.807  ####
  w = 1.1  loss =   3.578  #######
  w = 1.2  loss =   5.947  ############
  w = 1.3  loss =   8.918  ##################
  w = 1.4  loss =  12.487  #########################
  w = 1.5  loss =  16.657  #################################
```

Gira la testa a sinistra: è una valle. Il fondo sta fra 0,7 e 0,8.
</details>

**Passo 4.** Cerca il fondo a mano: prova pesi fra 0,7 e 0,8 finché la loss non smette di scendere.

```
python3 lessons/01-loss/lesson.py --w 0.75
```

<details><summary>Atteso</summary>

Il fondo è a 0,755, con loss 0,0067. Non arriva a zero: i dati non sono perfetti, e un solo peso non può
accontentare tutte e quattro le camminate.
</details>

## La parola nuova

- **Loss** (*funzione di perdita*, o di costo): il numero che dice quanto sbaglia il modello sui dati. Quando
  si addestra un modello, quello che si guarda scendere sullo schermo è questo.
- **Errore quadratico medio** (*MSE*): la ricetta di loss usata qui. Ce ne sono altre; più avanti ne useremo
  una adatta alle parole.

## Fatto quando…

Hai trovato a mano un peso con loss sotto 0,01, e sai dire perché la loss non può arrivare a zero.

← [Lezione 00](../00-one-weight/README.md) · → [Lezione 02 · La pendenza](../02-slope/README.md)
