import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

LEFT, LOW, WIDE, TALL = -6.5, -2.5, 0.4, 3.7


def term(n):
    return n * n / 2 ** n


def bar(n, height, color, opacity):
    x = LEFT + WIDE * (n - 1)
    return m.Polygon([x + 0.04, LOW, 0], [x + WIDE - 0.04, LOW, 0], [x + WIDE - 0.04, LOW + TALL * height, 0], [x + 0.04, LOW + TALL * height, 0], color=color,
                     fill_color=color, fill_opacity=opacity, stroke_width=1.5)


class Room(Piece):
    def construct(self):
        title = words("¿Cuánto queda de un término al siguiente?", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        base = m.Line([LEFT, LOW, 0], [LEFT + 14.2 * WIDE, LOW, 0], color=MUTED, stroke_width=2)
        names = m.VGroup(*[tex(str(n), size=24, color=MUTED).move_to([LEFT + WIDE * (n - 0.5), LOW - 0.25, 0]) for n in range(1, 15)])
        rule = tex(r"\sum_{n=1}^{\infty} \frac{n^2}{2^n}", size=46, color=BLUE).move_to([3.8, 1.9, 0])
        bars = [bar(n, term(n), BLUE, 0.6) for n in range(1, 15)]
        self.play(m.FadeIn(title), m.FadeIn(base), m.FadeIn(names), m.FadeIn(rule))
        self.play(m.LaggedStart(*[m.FadeIn(part) for part in bars], lag_ratio=0.15), run_time=1.6)
        ask = tex(r"\frac{a_{n+1}}{a_n} = \frac{1}{2}\left(1 + \frac{1}{n}\right)^2", size=42).move_to([3.8, 0.65, 0])
        self.play(m.FadeIn(ask))
        shown = None
        for n in (1, 2, 3, 4, 5, 13):
            ratio = term(n + 1) / term(n)
            color = RED if ratio > 1 else GREEN
            pair = m.VGroup(bar(n, term(n), AMBER, 0.85), bar(n + 1, term(n + 1), AMBER, 0.85)).set_z_index(3)
            value = tex(rf"n = {n}: \quad {ratio:.3f}", size=46, color=color).move_to([3.8, -0.35, 0])
            if shown:
                self.play(m.FadeOut(shown, run_time=0.25), m.FadeIn(pair), m.FadeIn(value), run_time=0.5)
            else:
                self.play(m.FadeIn(pair), m.FadeIn(value), run_time=0.5)
            shown = m.VGroup(pair, value)
            self.wait(0.6)
        limit = tex(r"L = \lim_{n \to \infty} \frac{a_{n+1}}{a_n} = \lim_{n \to \infty} \sqrt[n]{a_n} = \frac{1}{2}", size=38, color=GREEN).move_to([3.8, -0.45, 0])
        self.play(m.FadeOut(shown), m.FadeIn(limit))
        self.wait(0.5)
        cover = [bar(n, term(5) * 0.75 ** (n - 5), GREEN, 0.28) for n in range(5, 15)]
        fits = words("desde $n = 5$, cabe bajo una geométrica de razón 0.75", size=25, color=GREEN).move_to([3.8, -1.35, 0])
        self.play(m.LaggedStart(*[m.FadeIn(part) for part in cover], lag_ratio=0.15), m.FadeIn(fits), run_time=1.6)
        self.wait(0.8)
        cases = m.VGroup(tex("L < 1", size=38, color=GREEN), words("converge", size=30, color=GREEN), tex("L > 1", size=38, color=RED), words("diverge", size=30, color=RED),
                         tex("L = 1", size=38, color=AMBER), words("no decide", size=30, color=AMBER))
        for k in range(3):
            cases[2 * k].move_to([1.75 + 2.05 * k, -2.3, 0])
            cases[2 * k + 1].move_to([1.75 + 2.05 * k, -2.85, 0])
        self.play(m.LaggedStart(*[m.FadeIn(part) for part in cases], lag_ratio=0.2), run_time=1.6)
        self.wait(0.8)
        end = words("Si al final los términos se achican como una geométrica, la serie converge", size=32).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
