import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, AMBER, RED, GREEN

DIVISORS = [1, 2, 3, 4, 6, 12]
MU = {1: 1, 2: -1, 3: -1, 4: 0, 6: 1, 12: 0}


class Room(Piece):
    def construct(self):
        title = words("Los divisores de 12", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        items = m.VGroup(*[tex(str(d), size=52) for d in DIVISORS]).arrange(m.RIGHT, buff=1.0).move_to(m.UP * 1.6)
        self.play(m.FadeIn(title))
        self.play(m.LaggedStart(*[m.FadeIn(i, shift=m.DOWN * 0.2) for i in items], lag_ratio=0.12))
        self.wait(0.6)

        rows = [
            (r"\tau(12) = 6", "cuántos son", BLUE),
            (r"\sigma(12) = 28", "cuánto suman", TEAL),
        ]
        shown = m.VGroup()
        for k, (formula, text, color) in enumerate(rows):
            line = m.VGroup(tex(formula, size=40, color=color), words(text, size=30, color=MUTED)).arrange(m.RIGHT, buff=0.5)
            line.move_to([0, 0.4 - 0.8 * k, 0])
            shown.add(line)
            self.play(m.Indicate(items, color=color), m.FadeIn(line))
            self.wait(0.8)

        third = words("Möbius: $0$ si hay un cuadrado, si no $(-1)^{\\#\\text{primos}}$", size=32, color=MUTED).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, third), m.FadeOut(shown))
        values = m.VGroup()
        for d, item in zip(DIVISORS, items):
            v = MU[d]
            color = DIM if v == 0 else (GREEN if v > 0 else RED)
            value = tex(f"{v:+d}" if v else "0", size=40, color=color).next_to(item, m.DOWN, buff=0.5)
            values.add(value)
        self.play(m.LaggedStart(*[m.FadeIn(v, shift=m.DOWN * 0.2) for v in values], lag_ratio=0.2), run_time=2)
        squares = m.VGroup(*[m.SurroundingRectangle(items[i], color=DIM, buff=0.12) for i in (3, 5)])
        note = words("4 y 12 tienen el cuadrado $2^2$", size=30, color=MUTED).move_to(m.DOWN * 0.9)
        self.play(m.Create(squares), m.FadeIn(note))
        self.wait(1)
        total = tex(r"\sum_{d \mid 12} \mu(d) = 1 - 1 - 1 + 0 + 1 + 0 = 0", size=40, color=AMBER).move_to(m.DOWN * 2.1)
        self.play(m.Write(total))
        rule = words("La suma es 0 para todo $n > 1$", size=32, color=AMBER).to_edge(m.DOWN, buff=0.4)
        self.play(m.FadeIn(rule))
        self.wait(3)
