#!/usr/bin/env python3
"""Draw the pictures of the lessons as SVG files, from the same numbers the lessons use.

Usage: python3 tools/figures.py
"""
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAPER, INK, MUTED, CLAY, BLUE, GREEN = "#faf5ee", "#2b211b", "#6b5a4e", "#a4481f", "#2f5d8a", "#2f6b3a"
WALKS = [(2, 1.5), (4, 3.1), (6, 4.4), (8, 6.1)]


def svg(width, height, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" '
            f'font-family="system-ui, sans-serif" font-size="15">\n<title>{title}</title>\n'
            f'<rect width="{width}" height="{height}" rx="12" fill="{PAPER}"/>\n' + "\n".join(body) + "\n</svg>\n")


def text(x, y, words, color=INK, anchor="middle", size=15, weight="normal"):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}">{words}</text>'


def line(x1, y1, x2, y2, color=INK, width=2, dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{width}" stroke-linecap="round"{extra}/>'


def arrow(x1, y1, x2, y2, color=INK, width=2.5):
    angle = math.atan2(y2 - y1, x2 - x1)
    head = [(x2 - 11 * math.cos(angle - s), y2 - 11 * math.sin(angle - s)) for s in (0.4, -0.4)]
    points = f"{x2:.1f},{y2:.1f} " + " ".join(f"{x:.1f},{y:.1f}" for x, y in head)
    return line(x1, y1, x2 - 6 * math.cos(angle), y2 - 6 * math.sin(angle), color, width) + f'<polygon points="{points}" fill="{color}"/>'


def circle(x, y, r, fill, stroke=INK):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'


def box(x, y, w, h, fill, stroke=INK):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'


def curve(points, color, width=3):
    path = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in points)
    return f'<path d="{path}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round"/>'


def loss(weight):
    return sum((weight * x - y) ** 2 for x, y in WALKS) / len(WALKS)


class Plot:
    """A plain chart: maps data to pixels and draws the two axes."""

    def __init__(self, x0, x1, y0, y1, left=70, top=30, width=520, height=300):
        self.x0, self.x1, self.y0, self.y1 = x0, x1, y0, y1
        self.left, self.top, self.width, self.height = left, top, width, height

    def px(self, x):
        return self.left + (x - self.x0) / (self.x1 - self.x0) * self.width

    def py(self, y):
        return self.top + self.height - (y - self.y0) / (self.y1 - self.y0) * self.height

    def axes(self, xlabel, ylabel, xticks, yticks):
        parts = [line(self.left, self.py(self.y0), self.left + self.width, self.py(self.y0), MUTED),
                 line(self.left, self.top, self.left, self.top + self.height, MUTED)]
        for value in xticks:
            parts.append(text(self.px(value), self.py(self.y0) + 22, f"{value:g}", MUTED))
        for value in yticks:
            parts.append(text(self.left - 10, self.py(value) + 5, f"{value:g}", MUTED, "end"))
        parts.append(text(self.left + self.width / 2, self.top + self.height + 48, xlabel, INK))
        parts.append(f'<text transform="translate(22 {self.top + self.height / 2}) rotate(-90)" fill="{INK}" text-anchor="middle">{ylabel}</text>')
        return parts


def program_vs_model():
    body = [text(170, 36, "Un programma normale", INK, weight="bold", size=17),
            box(30, 60, 120, 50, "#fff"), text(90, 91, "la regola"),
            box(30, 130, 120, 50, "#fff"), text(90, 161, "i dati"),
            arrow(150, 85, 196, 112), arrow(150, 155, 196, 128),
            box(200, 95, 70, 50, CLAY, CLAY), text(235, 126, "PC", "#fff", weight="bold"),
            arrow(270, 120, 306, 120), text(322, 125, "le risposte", INK, "start"),
            text(170, 215, "la regola la scrive una persona", MUTED),
            line(425, 20, 425, 230, "#dccbb8", 2, "6 6"),
            text(620, 36, "Un modello che impara", INK, weight="bold", size=17),
            box(450, 60, 120, 50, "#fff"), text(510, 91, "i dati"),
            box(450, 130, 120, 50, "#fff"), text(510, 161, "le risposte"),
            arrow(570, 85, 616, 112), arrow(570, 155, 616, 128),
            box(620, 95, 70, 50, CLAY, CLAY), text(655, 126, "PC", "#fff", weight="bold"),
            arrow(690, 120, 726, 120), text(742, 125, "la regola", INK, "start"),
            text(620, 215, "la regola la trova il computer, dagli esempi", MUTED)]
    return svg(840, 240, body, "A sinistra un programma: regola e dati entrano, escono le risposte. A destra un modello: dati e risposte entrano, esce la regola.")


def walks():
    plot = Plot(0, 9, 0, 7.5)
    body = plot.axes("passi (migliaia)", "chilometri", [0, 2, 4, 6, 8], [0, 2, 4, 6])
    for weight, color, label in ((0.5, BLUE, "peso 0,5"), (0.8, GREEN, "peso 0,8")):
        body.append(line(plot.px(0), plot.py(0), plot.px(9), plot.py(9 * weight), color, 3))
        body.append(text(plot.px(9) + 6, plot.py(9 * weight) + 5, label, color, "start"))
    for x, y in WALKS:
        body.append(line(plot.px(x), plot.py(y), plot.px(x), plot.py(0.5 * x), BLUE, 1.5, "4 4"))
        body.append(circle(plot.px(x), plot.py(y), 7, CLAY))
    body.append(text(plot.px(6.2), plot.py(1.1), "● le camminate vere", CLAY, "start"))
    return svg(700, 390, body, "Le quattro camminate come punti, e due rette: quella del peso 0,5 passa sotto i punti, quella del peso 0,8 appena sopra.")


def valley(with_slopes=False):
    plot = Plot(0, 1.5, 0, 18)
    body = plot.axes("peso", "loss (quanto sbaglia)", [0, 0.25, 0.5, 0.75, 1, 1.25, 1.5], [0, 5, 10, 15])
    body.append(curve([(plot.px(i / 100), plot.py(loss(i / 100))) for i in range(0, 151)], CLAY))
    body.append(circle(plot.px(0.755), plot.py(loss(0.755)), 7, GREEN))
    body.append(text(plot.px(0.755), plot.py(loss(0.755)) - 16, "il fondo: 0,755", GREEN))
    if with_slopes:
        for weight, label, dx in ((0.3, "qui si scende a destra", 0.12), (1.2, "qui si scende a sinistra", -0.12)):
            slope = 60 * weight - 45.3
            x, y = plot.px(weight), plot.py(loss(weight))
            body.append(circle(x, y, 6, BLUE))
            body.append(arrow(x, y, plot.px(weight + dx), plot.py(loss(weight) + slope * dx), BLUE))
            body.append(text(x + (14 if dx > 0 else -14), y - (14 if dx > 0 else 44), label, BLUE, "start" if dx > 0 else "end"))
    title = "La loss per ogni peso disegna una valle: alta ai lati, col fondo a 0,755."
    return svg(700, 390, body, title + (" Due frecce mostrano da che parte scende il terreno." if with_slopes else ""))


def neuron():
    body = [text(360, 34, "Un neurone", INK, weight="bold", size=17)]
    inputs = [(95, "pizze", "× peso 1"), (175, "bibite", "× peso 2")]
    for y, name, label in inputs:
        body += [box(40, y - 25, 110, 50, "#fff"), text(95, y + 5, name),
                 arrow(150, y, 322, 138 + (y - 135) * 0.25), text(236, y - 8 if y < 135 else y + 22, label, BLUE)]
    body += [circle(360, 135, 40, CLAY, CLAY), text(360, 141, "somma", "#fff", weight="bold"),
             box(305, 215, 110, 40, "#fff"), text(360, 241, "+ bias"), arrow(360, 215, 360, 177),
             arrow(400, 135, 520, 135), box(524, 110, 130, 50, "#fff"), text(589, 141, "il conto")]
    return svg(700, 275, body, "Un neurone: ogni ingresso è moltiplicato per il suo peso, tutto viene sommato, si aggiunge il bias ed esce un numero.")


def sigmoid_curve():
    plot = Plot(-8, 8, 0, 1, height=240)
    body = plot.axes("la somma del neurone", "quello che esce", [-8, -4, 0, 4, 8], [0, 0.5, 1])
    body.append(line(plot.px(-8), plot.py(0.5), plot.px(8), plot.py(0.5), "#dccbb8", 1.5, "5 5"))
    body.append(curve([(plot.px(i / 10), plot.py(1 / (1 + math.exp(-i / 10)))) for i in range(-80, 81)], CLAY))
    body += [text(plot.px(-7.7), plot.py(0.28), "molto negativa: quasi 0", MUTED, "start"),
             text(plot.px(7.9), plot.py(0.76), "molto positiva: quasi 1", MUTED, "end"),
             circle(plot.px(0), plot.py(0.5), 6, BLUE), text(plot.px(0) + 12, plot.py(0.5) + 20, "somma 0: 0,5 (boh)", BLUE, "start")]
    return svg(700, 330, body, "La sigmoide: schiaccia qualunque somma fra 0 e 1. Somme molto negative danno quasi 0, molto positive quasi 1, zero dà 0,5.")


def one_line():
    panels = [("in serie", [0, 0, 0, 1], ((0.3, 1.25), (1.25, 0.3))),
              ("in parallelo", [0, 1, 1, 1], ((-0.25, 0.75), (0.75, -0.25))),
              ("luce delle scale", [0, 1, 1, 0], None)]
    body = []
    for n, (name, lamp, cut) in enumerate(panels):
        left = 40 + n * 270
        px = lambda v: left + 40 + v * 120
        py = lambda v: 210 - v * 120
        body += [text(left + 100, 36, name, INK, weight="bold", size=16),
                 line(px(-0.3), py(0), px(1.35), py(0), MUTED, 1.5), line(px(0), py(-0.3), px(0), py(1.3), MUTED, 1.5),
                 text(px(1.35), py(0) + 22, "interruttore 1 →", MUTED, "end", 12),
                 f'<text transform="translate({px(0) - 38:.0f} {py(0.2):.0f}) rotate(-90)" fill="{MUTED}" font-size="12">interruttore 2 →</text>']
        if cut:
            body.append(line(px(cut[0][0]), py(cut[0][1]), px(cut[1][0]), py(cut[1][1]), BLUE, 3))
        else:
            body.append(text(left + 100, 268, "nessuna retta li separa", BLUE, size=14))
        for (a, b), on in zip(((0, 0), (0, 1), (1, 0), (1, 1)), lamp):
            body.append(circle(px(a), py(b), 11, "#f2c230" if on else "#fff"))
    body.append(text(430, 300, "giallo = lampadina accesa, bianco = spenta. Un neurone solo sa tirare una retta sola.", MUTED, size=14))
    return svg(860, 320, body, "Tre riquadri con le quattro posizioni dei due interruttori. In serie e in parallelo una retta separa le accese dalle spente; nella luce delle scale no.")


def network(backward=False):
    body = [text(350, 32, "La colpa torna indietro" if backward else "Tre neuroni, due strati", INK, weight="bold", size=17)]
    ins = [(70, 100, "int. 1"), (70, 200, "int. 2")]
    hid = [(300, 100, "almeno uno?"), (300, 200, "tutti e due?")]
    out = (530, 150, "lampadina?")
    names = hid if not backward else [(300, 100, "neurone A"), (300, 200, "neurone B")]
    for x, y, _ in ins:
        for hx, hy, _ in hid:
            body.append(line(x + 45, y, hx - 48, hy, MUTED, 2))
    for hx, hy, _ in hid:
        body.append(line(hx + 48, hy, out[0] - 48, out[1], MUTED, 2))
    for x, y, name in ins:
        body += [box(x - 45, y - 22, 90, 44, "#fff"), text(x, y + 5, name)]
    for x, y, name in names:
        body += [circle(x, y, 46, CLAY, CLAY), text(x, y + 5, name, "#fff", size=13, weight="bold")]
    body += [circle(out[0], out[1], 46, CLAY, CLAY), text(out[0], out[1] + 5, out[2] if not backward else "finale", "#fff", size=13, weight="bold")]
    body += [text(70, 262, "ingressi", MUTED), text(300, 276, "primo strato", MUTED), text(530, 226, "secondo strato", MUTED)]
    if backward:
        # room for the arrow: everything but the title moves down
        body = [body[0], '<g transform="translate(0 34)">', *body[1:], "</g>"]
        body += [arrow(110, 72, 590, 72, GREEN, 3), text(350, 64, "avanti: si calcola la risposta", GREEN, size=13),
                 arrow(590, 330, 110, 330, BLUE, 3), text(350, 350, "indietro: si distribuisce la colpa dell'errore", BLUE, size=13),
                 text(640, 189, "errore", BLUE, "start", 14, "bold")]
    return svg(700, 365 if backward else 295, body,
               "Due interruttori entrano in due neuroni del primo strato, che entrano in un neurone finale."
               + (" Una freccia va avanti per calcolare la risposta, una torna indietro per distribuire la colpa." if backward else ""))


FIGURES = {
    "00-rule-by-hand/program-vs-model.svg": program_vs_model(),
    "01-one-weight/walks.svg": walks(),
    "03-valley/valley.svg": valley(),
    "04-slope/slope.svg": valley(with_slopes=True),
    "08-neuron/neuron.svg": neuron(),
    "09-activation/sigmoid.svg": sigmoid_curve(),
    "10-layers/one-line.svg": one_line(),
    "10-layers/layers.svg": network(),
    "13-backprop/backprop.svg": network(backward=True),
}

if __name__ == "__main__":
    for name, content in FIGURES.items():
        (ROOT / "lessons" / name).write_text(content)
        print(f"drawn  lessons/{name}")
