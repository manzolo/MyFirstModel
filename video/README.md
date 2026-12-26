# I video

Un video per lezione, un minuto e mezzo circa, con **gli stessi passi numerati** della pagina: chi guarda soltanto segue lo
stesso percorso di chi scrive.

- **Formato** (deciso da Andrea il 2026-12-25): voce italiana, sottotitoli italiani e inglesi.
- `clips/NN-name.mjs` è il copione: una scena è una frase in due lingue più quello che succede sulla pagina. `clips/lib.mjs`
  sono i gesti (inquadra un testo, premi Esegui, colora una riga).
- **Prima la voce, poi la ripresa**: ogni scena resta sullo schermo esattamente quanto dura la sua frase.
- In git stanno copioni, sottotitoli (`.vtt`) e capitoli (`.chapters.json`). I file `.mp4` stanno sul ramo `media` (qui sotto): se manca, la pagina scrive «video
  non ancora girato».
- Voce sintetica XTTS-v2: licenza per il **solo uso non commerciale**.

## Rifare un video

Servono la VM delle riprese (`mbot studio`) e `~/Workspaces/qemu/qemu-iso-lab`.

```
python3 video/make.py voice 05-training
python3 video/make.py check 05-training
mbot studio up && mbot studio session && eval "$(mbot studio env)"
video/studio.sh
cd ~/Workspaces/qemu/qemu-iso-lab
node tools/tour/rec.mjs ~/Workspaces/edu/MyFirstModel/video/clips/05-training.mjs --dry
node tools/tour/rec.mjs ~/Workspaces/edu/MyFirstModel/video/clips/05-training.mjs
python3 ~/Workspaces/edu/MyFirstModel/video/make.py mux artifacts/tour/out 05-training
mbot studio down
```

`video/studio.sh` porta nella VM l'**ultimo commit**: prima si committa. La prova a vuoto (`--dry`) lascia una foto per scena in
`artifacts/tour/out/<clip>.rehearsal/`: si guardano prima di girare. Le parole che la voce legge male si correggono in `SPOKEN`
(`make.py`), mai nei sottotitoli.

## Dove stanno gli mp4

Sul ramo `media` di GitHub, che contiene solo quelli: chi scarica le lezioni non si porta dietro i video. Il ramo ha **un commit solo**,
riscritto ogni volta, così le riprese vecchie non si accumulano. Dopo aver rifatto un video:

```
video/publish.sh
```

La pagina online la compone `.github/workflows/pages.yml` (le lezioni da `main`, i video da `media`). Parte solo a mano.
