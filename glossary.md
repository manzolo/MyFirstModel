# Glossario

Una parola entra qui solo dopo che l'abbiamo costruita. Fra parentesi la lezione dove nasce.

- **Addestramento** (*training*) — trovare i pesi ripetendo una mossa: un passetto contro la pendenza. (00, 05)
- **Backpropagation** — calcolare tutte le pendenze di una rete facendo tornare indietro l'errore, strato
  per strato. (13)
- **Bias** — il numero che un neurone somma alla fine, qualunque sia l'ingresso. Si impara come un peso. (07)
- **Classificazione** — rispondere con una categoria (sì/no) invece che con una quantità. (09)
- **Convergere / divergere** — la loss scende e si ferma, oppure sale: dipende dal learning rate. (06)
- **Derivata** — la pendenza in un punto preciso. Spostare il peso di un pelo la stima, le formule la danno esatta. (12)
- **Discesa del gradiente** (*gradient descent*) — il metodo di addestramento: muovere ogni peso contro la
  sua pendenza. (05)
- **Errore quadratico medio** — una ricetta di loss: la media degli sbagli al quadrato. (02)
- **Esempi**, o **dati** — i casi di cui si conosce già la risposta giusta. (00)
- **Forward pass / backward pass** — il giro in avanti (calcolare la risposta) e quello all'indietro
  (distribuire la colpa). (13)
- **Funzione di attivazione** — la funzione che un neurone applica alla sua somma prima di rispondere. (09)
- **Generalizzare** — rispondere bene a casi nuovi, non presenti negli esempi. (08)
- **Gradient check** — controllare la backpropagation confrontandola con le pendenze a tentativi. (13)
- **Gradiente** — l'elenco delle pendenze, una per ogni parametro. (04, 07)
- **Inizializzazione** — i valori di partenza dei pesi, scelti a caso. (11)
- **Learning rate** — il numero per cui si moltiplica la pendenza per avere la mossa. Troppo piccolo non si arriva,
  troppo grande si esplode; il valore buono cambia da un problema all'altro. (06)
- **Loss** — il numero che dice quanto sbaglia il modello sugli esempi. Più è basso, meglio è. (02)
- **Minimo** — il fondo della valle: il punto dove la loss è la più bassa. (03)
- **Minimo locale** — una conca che non è il punto più basso; la discesa può fermarsi lì. (11)
- **Modello** — una regola trovata dal computer a partire da esempi, invece che scritta da una persona. (00)
- **Mossa** (*step*, iterazione) — una correzione dei pesi. (05)
- **Neurone** — il mattone delle reti: somma pesata degli ingressi, più bias, poi attivazione. (08, 09)
- **Parametro** — un numero regolabile del modello. «7 miliardi di parametri» = 7 miliardi di questi. (01)
- **Pendenza** — quanto cambia la loss diviso quanto si è spostato il peso: quanto è ripido lì, e verso dove. (04)
- **Peso** (*weight*) — un numero regolabile dentro il modello. Quello che il modello ha imparato sta lì. (01)
- **Regola della catena** (*chain rule*) — se l'errore attraversa più passaggi, la colpa si ottiene
  moltiplicando l'effetto di ognuno, andando all'indietro. (12)
- **Rete neurale** — neuroni organizzati in strati, uno dopo l'altro. (10)
- **Seme** (*seed*) — il numero da cui parte la sequenza casuale; fissarlo rende una prova ripetibile. (11)
- **Sigmoide** — un'attivazione che schiaccia qualunque numero fra 0 e 1. (09)
- **Somma pesata** — ogni ingresso per il suo peso, tutto sommato. (08)
- **Strato** (*layer*), **strato nascosto** — un gruppo di neuroni che guardano gli stessi ingressi; nascosto
  se le sue risposte servono solo allo strato dopo. (10)
- **XOR** — il circuito della luce delle scale: l'esempio classico di ciò che un neurone solo non sa fare. (10)
