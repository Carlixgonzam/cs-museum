import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

ROWS = [("verano", "caliente", "soleado", 0.30), ("verano", "caliente", "lluvia", 0.05), ("verano", "frío", "soleado", 0.10), ("verano", "frío", "lluvia", 0.05),
        ("invierno", "caliente", "soleado", 0.10), ("invierno", "caliente", "lluvia", 0.05), ("invierno", "frío", "soleado", 0.15), ("invierno", "frío", "lluvia", 0.20)]
SHADES = {"soleado": AMBER, "lluvia": BLUE}
LEFT, TOP, STEP, UNIT = -1.75, 1.45, 0.5, 5.0
START = 2.45


def level(k):
    return TOP - STEP * k


def bar(x, y, share, color, opacity=0.75):
    return m.Rectangle(width=UNIT * share, height=0.3, color=color, fill_color=color, fill_opacity=opacity, stroke_width=1.5).move_to([x + UNIT * share / 2, y, 0])


class Room(Piece):
    def construct(self):
        title = words("Una tabla que responde cualquier pregunta", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        heads = m.VGroup(*[words(text, size=26, color=MUTED).move_to([x, 2.05, 0]) for text, x in (("estación", -6.1), ("temperatura", -4.55), ("clima", -3.1), ("$P$", -2.15))])
        rule = m.Line([-6.8, 1.77, 0], [-0.3, 1.77, 0], color=MUTED, stroke_width=2)
        lines, bars = [], []
        for k, (season, heat, sky, share) in enumerate(ROWS):
            y = level(k)
            lines.append(m.VGroup(words(season, size=26).move_to([-6.1, y, 0]), words(heat, size=26).move_to([-4.55, y, 0]), words(sky, size=26, color=SHADES[sky]).move_to([-3.1, y, 0]), tex(f"{share:.2f}", size=30).move_to([-2.15, y, 0])))
            bars.append(bar(LEFT, y, share, SHADES[sky]))
        self.play(m.FadeIn(title), m.FadeIn(heads), m.FadeIn(rule))
        self.play(m.LaggedStart(*[m.FadeIn(m.VGroup(line, block)) for line, block in zip(lines, bars)], lag_ratio=0.12), run_time=1.5)
        self.wait(0.6)

        def answer(question, keep, top, steps):
            ask = tex(question, size=38).move_to([3.8, top, 0])
            lost = [k for k, row in enumerate(ROWS) if not keep(row)]
            self.play(m.FadeIn(ask))
            if steps:
                self.play(m.FadeIn(words("1. se dejan las filas que cumplen", size=28, color=GREEN).move_to([3.8, top - 0.5, 0])), run_time=0.6)
            self.play(*[lines[k].animate.set_opacity(0.2) for k in lost], *[bars[k].animate.set_opacity(0.15) for k in lost], run_time=0.8)
            self.wait(0.5)
            if steps:
                self.play(m.FadeIn(words("2. se suma lo que no se preguntó", size=28, color=GREEN).move_to([3.8, top - 0.95, 0])), run_time=0.6)
            low = top - (2.05 if steps else 0.6)
            spots = {"soleado": low, "lluvia": low - 0.5}
            names = m.VGroup(*[words(sky, size=26, color=SHADES[sky]).move_to([START - 0.65, y, 0]) for sky, y in spots.items()])
            sums, flights, pieces = {"soleado": 0.0, "lluvia": 0.0}, [], []
            for k, row in enumerate(ROWS):
                if k in lost:
                    continue
                sky, share = row[2], row[3]
                copy = bar(LEFT, level(k), share, SHADES[sky])
                self.add(copy)
                flights.append(copy.animate.move_to([START + UNIT * (sums[sky] + share / 2), spots[sky], 0]))
                pieces.append(copy)
                sums[sky] += share
            self.play(m.FadeIn(names), *flights, run_time=1.2)
            marks = m.VGroup(*[tex(f"{sums[sky]:.2f}", size=30).move_to([START + UNIT * sums[sky] + 0.45, y, 0]) for sky, y in spots.items()])
            self.play(m.FadeIn(marks), run_time=0.5)
            self.wait(0.6)
            total = sum(sums.values())
            if steps:
                self.play(m.FadeIn(words(f"3. suman ${total:.2f}$: se divide por eso", size=28, color=GREEN).move_to([3.8, top - 1.4, 0])), run_time=0.6)
            grown = m.VGroup(*[bar(START, y, sums[sky] / total, SHADES[sky]) for sky, y in spots.items()])
            shares = m.VGroup(*[tex(f"{sums[sky] / total:.2f}", size=30).move_to([START + UNIT * sums[sky] / total + 0.45, y, 0]) for sky, y in spots.items()])
            self.play(m.FadeOut(marks), *[m.FadeOut(piece) for piece in pieces], m.FadeIn(grown), m.FadeIn(shares), run_time=0.8)
            self.wait(1)

        answer(r"P(\text{clima} \mid \text{invierno})", lambda row: row[0] == "invierno", 2.1, True)
        self.play(m.FadeIn(words("ahora se sabe que además hace calor:", size=28, color=MUTED).move_to([3.8, -1.05, 0])), run_time=0.6)
        answer(r"P(\text{clima} \mid \text{invierno}, \text{caliente})", lambda row: row[:2] == ("invierno", "caliente"), -1.6, False)
        cost = m.VGroup(words("con 3 variables de dos valores son 8 filas;", size=28, color=RED).move_to([-3.6, -2.65, 0]), words(f"con 30 serían ${2 ** 30:,}$".replace(",", r"\,"), size=28, color=RED).move_to([-3.6, -3.1, 0]))
        self.play(m.FadeIn(cost))
        self.wait(1.5)
        end = words("Filtrar, sumar y dividir bastan para responder", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
