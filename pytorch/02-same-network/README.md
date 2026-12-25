# In casa, con PyTorch 2 · La stessa rete, dieci righe

Capitolo **In casa, con PyTorch** · [🎬 video](../../video/pytorch-02-same-network.mp4) · [il codice](lesson.py)

## Dove siamo

L'officina è pronta. Prima di costruire cose nuove, rifacciamo una cosa vecchia: la rete della luce delle scale (lezione 13).
Così si vede che PyTorch **non fa magie**: fa quello che abbiamo fatto noi.

## L'idea

Ti ricordi il cerchio dei quattro pezzi? Modello, loss, pendenza, mossa. Eccolo in PyTorch:

```python
for _ in range(moves):
    optimizer.zero_grad()                              # dimentica le pendenze vecchie
    loss = ((network(INPUTS) - TRUTH) ** 2).mean()     # modello e loss
    loss.backward()                                    # pendenze
    optimizer.step()                                   # mossa
```

- `network(INPUTS)` calcola le risposte per tutti e quattro gli esempi in un colpo solo;
- `loss.backward()` è **tutta la nostra lezione 13** in una parola: la colpa torna indietro, strato per strato;
- `optimizer.step()` sposta ogni peso contro la sua pendenza, di un pezzetto deciso dal learning rate.

E la rete si descrive elencando gli strati:

```python
network = torch.nn.Sequential(
    torch.nn.Linear(2, 2), torch.nn.Sigmoid(),    # primo strato: 2 ingressi, 2 neuroni
    torch.nn.Linear(2, 1), torch.nn.Sigmoid(),    # neurone finale: 2 ingressi, 1 risposta
)
```

`Linear` è la somma pesata più il bias; `Sigmoid` è l'attivazione.

## Proviamo

**Passo 1.** Il controllo che conta. Diamo a PyTorch gli stessi nove pesi della lezione 13 e confrontiamo le pendenze: a sinistra
quelle del **nostro** codice, a destra le sue.

```
.venv/bin/python pytorch/02-same-network/lesson.py --check
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
   peso   fatte a mano    con PyTorch
      1   -0.002074698   -0.002074698
      2   -0.000358081   -0.000358081
      3   -0.002268001   -0.002268001
      4   -0.003377302   -0.003377302
      5   -0.003850366   -0.003850366
      6   -0.006266068   -0.006266068
      7   -0.026010510   -0.026010510
      8   -0.018523229   -0.018523229
      9   -0.045467244   -0.045467244
  sono le stesse pendenze
```

Uguali fino all'ultima cifra stampata. La backpropagation che hai costruito a mano è quella vera.
</details>

**Passo 2.** Addestriamola: stessa partenza, stesse 3000 mosse.

```
.venv/bin/python pytorch/02-same-network/lesson.py
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
stessi pesi di partenza della lezione 13 (seme 1), 3000 mosse
  interruttori   lampadina   la rete dice
  0  0           0             0.02
  0  1           1             0.98
  1  0           1             0.97
  1  1           0             0.02
  loss = 0.0006
```

Le stesse risposte della lezione 13, e la stessa loss.
</details>

**Passo 3.** E con la partenza sfortunata, il seme 2?

```
.venv/bin/python pytorch/02-same-network/lesson.py --seed 2
```

<details><summary>Cosa dovresti vedere</summary>

<!-- expected -->
```
stessi pesi di partenza della lezione 13 (seme 2), 3000 mosse
  interruttori   lampadina   la rete dice
  0  0           0             0.02
  0  1           1             0.50
  1  0           1             0.98
  1  1           0             0.50
  loss = 0.1257
```

Si blocca anche PyTorch, nello stesso punto della lezione 11. Un attrezzo migliore non cambia il paesaggio: quando un
addestramento non va, le cose da guardare sono sempre quelle.
</details>

## Cosa hai visto

- PyTorch calcola le stesse pendenze del nostro codice.
- Il cerchio è sempre lo stesso: modello, loss, pendenza, mossa.
- Quello che prima erano cinquanta righe adesso sono dieci.

## Le parole nuove

- **Autograd**: la parte di PyTorch che calcola le pendenze da sola (`backward`).
- **Ottimizzatore** (*optimizer*): il pezzo che fa la mossa. Il nostro si chiama SGD; ce ne sono di più furbi.
- **Tensore**: il nome che PyTorch dà alle tabelle di numeri.

## Fatto quando…

Sai dire quale riga del cerchio fa il lavoro della lezione 13.

← [1 · L'officina](../01-setup/README.md) · → [3 · Le cifre scritte a mano](../03-digits/README.md)
