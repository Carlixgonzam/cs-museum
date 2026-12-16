import manimgx as m
from style import Piece, Machine, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

CODE = "q01>q|q10>q|q__.f#q#011_"
SIDE, LEVEL = 0.53, -1.25
LEFT = -SIDE * len(CODE) / 2
SIGNS = {">": r"\rightarrow", "_": r"\sqcup", ".": r"\cdot", "|": r"\mid", "#": r"\#"}
SMALL, ROW, CELL = -5.2, 0.15, 0.58


def spot(k):
    return [LEFT + SIDE * (k + 0.5), LEVEL, 0]


def sign(symbol, color=INK, size=34):
    return tex(SIGNS.get(symbol, symbol), size=size, color=color)


def shade(k):
    if CODE[k] in "|#":
        return MUTED
    return BLUE if k < 17 else AMBER if k == 18 else GREEN


class Room(Piece):
    def construct(self):
        title = words("Una máquina que lee la tabla de otra", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        machine = Machine({"q": (-5.3, 1.35), "f": (-2.6, 1.35)}, radius=0.42)
        diagram = m.VGroup(machine.entry("q"), machine.loop("q", r"0 / 1 \quad 1 / 0", size=30), machine.edge("q", "f", r"\sqcup", size=30), machine.state("q"), machine.state("f", final=True))
        what = words("$M$ cambia ceros por unos y unos por ceros", size=28).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(diagram), m.FadeIn(what))
        word = "011_"
        boxes = m.VGroup(*[m.Square(side_length=CELL, color=MUTED, stroke_width=2).move_to([SMALL + CELL * (k + 0.5), ROW, 0]) for k in range(4)])
        small = [sign(symbol, GREEN if symbol != "_" else MUTED, 36).move_to([SMALL + CELL * (k + 0.5), ROW, 0]) for k, symbol in enumerate(word)]
        self.play(m.FadeIn(boxes), *[m.FadeIn(mark) for mark in small])
        self.wait(0.6)
        write = words("sus tres instrucciones se pueden escribir", size=28, color=BLUE).move_to([3.8, 1.45, 0])
        cells = [m.Square(side_length=SIDE, color=MUTED, stroke_width=2).move_to(spot(k)) for k in range(len(CODE))]
        marks = [sign(symbol, shade(k)).move_to(spot(k)) for k, symbol in enumerate(CODE)]
        self.play(m.FadeIn(write), m.LaggedStart(*[m.FadeIn(m.VGroup(cells[k], marks[k])) for k in range(17)], lag_ratio=0.06), run_time=1.6)
        labels = m.VGroup(words("la tabla de $M$", size=28, color=BLUE).move_to([spot(8)[0], LEVEL - 0.62, 0]), words("estado", size=28, color=AMBER).move_to([spot(18)[0] - 0.1, LEVEL - 0.62, 0]), words("entrada", size=28, color=GREEN).move_to([spot(22)[0] - 0.2, LEVEL - 0.62, 0]))
        self.play(m.FadeIn(labels[0]), run_time=0.4)
        rest = words("y al lado, el estado y la entrada", size=28, color=GREEN).move_to([3.8, 0.95, 0])
        self.play(m.FadeIn(rest), *[m.FadeIn(m.VGroup(cells[k], marks[k])) for k in range(17, 24)], m.FadeIn(labels[1]), m.FadeIn(labels[2]))
        same = words("la máquina universal $U$ solo mira esta cinta", size=28, color=MUTED).move_to([3.8, 0.3, 0])
        self.play(m.FadeIn(same))
        self.wait(0.9)
        pointer = m.Triangle(color=AMBER, fill_color=AMBER, fill_opacity=1, stroke_width=0).scale(0.13).move_to([SMALL + CELL / 2, ROW - 0.45, 0])
        glow = machine.glow("q")
        frame = m.Square(side_length=SIDE, color=AMBER, stroke_width=6).move_to(spot(20)).set_z_index(5)
        self.play(m.FadeIn(pointer), m.FadeIn(glow), m.FadeIn(frame), run_time=0.5)
        note = None
        for k, symbol in enumerate(word):
            rule = {"0": 0, "1": 6, "_": 12}[symbol]
            pace = 0.8 if k == 0 else 0.5
            seen = SIGNS.get(symbol, symbol)
            fresh = words(f"está en $q$ y lee ${seen}$: busca la regla que empieza así", size=28, color=AMBER).move_to([0, -2.65, 0])
            if note:
                self.remove(note)
            self.add(fresh)
            note = fresh
            bar = m.Rectangle(width=SIDE * 5, height=SIDE + 0.08, color=AMBER, stroke_width=6).move_to(spot(rule + 2)).set_z_index(5)
            self.play(m.FadeIn(bar), run_time=pace)
            self.wait(0.6 if k == 0 else 0.25)
            if symbol != "_":
                other = "1" if symbol == "0" else "0"
                one, two = sign(other, ORANGE, 36).move_to(small[k].get_center()), sign(other, ORANGE).move_to(spot(20 + k))
                self.play(m.FadeOut(small[k]), m.FadeOut(marks[20 + k]), m.FadeIn(one), m.FadeIn(two), run_time=pace)
                self.play(pointer.animate.shift([CELL, 0, 0]), frame.animate.shift([SIDE, 0, 0]), m.FadeOut(bar), run_time=pace)
            else:
                done = sign("f", AMBER).move_to(spot(18))
                self.play(m.FadeOut(marks[18]), m.FadeIn(done), glow.animate.move_to(machine.at("f")), run_time=0.7)
                self.play(m.FadeOut(bar), run_time=0.3)
        self.remove(note)
        equal = words("$U$ terminó con lo mismo que $M$: $011$ se volvió $100$", size=30, color=GREEN).move_to([0, -2.65, 0])
        self.play(m.FadeIn(equal))
        self.wait(1.4)
        end = words("Cambiar la tabla cambia la tarea, y la máquina es la misma", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
