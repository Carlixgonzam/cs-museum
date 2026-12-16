from itertools import product

import manimgx as m
from style import Piece, Space, grow, tex, words, MUTED, BLUE, TEAL, AMBER, RED, GREEN

B1 = (1, 0, 0)
B2 = (1, 1, 0)
B3 = (1, 1, 1)


def combine(a, b, c):
    return tuple(a * p + b * q + c * r for p, q, r in zip(B1, B2, B3))


class Room(Piece):
    def construct(self):
        space = Space(center=(-3.5, -0.5), unit=1.15, turn=-40)
        title = words("¿Cuántos vectores hacen falta?", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        self.play(m.FadeIn(title))
        rows = []
        for k, (text, color) in enumerate([("una recta", BLUE), ("un plano", TEAL), ("todo el espacio", GREEN)]):
            many = "1 vector:" if k == 0 else f"{k + 1} vectores:"
            rows.append(words(f"{many} {text}", size=34, color=color).move_to([3.8, 1.9 - 0.75 * k, 0]))

        a = space.arrow(B1, BLUE, width=8)
        grow(self, a)
        line = space.line((-2.3, 0, 0), (2.3, 0, 0), BLUE, 3, layer=1)
        line_dots = m.VGroup(*[space.dot(combine(i, 0, 0), BLUE, 0.07) for i in (-2, -1, 2)])
        self.play(m.FadeIn(line), m.FadeIn(line_dots), m.FadeIn(rows[0]))
        self.wait(0.8)

        b = space.arrow(B2, TEAL, width=8)
        grow(self, b)
        sheet = space.patch([combine(-1, -1, 0), combine(1, -1, 0), combine(1, 1, 0), combine(-1, 1, 0)], TEAL, 0.28)
        sheet_dots = m.VGroup(*[space.dot(combine(i, j, 0), TEAL, 0.07) for i, j in product((-1, 0, 1), (-1, 1)) if (i, j) != (0, 1)])
        self.play(m.FadeIn(sheet), m.FadeIn(sheet_dots), m.FadeIn(rows[1]))
        self.play(space.turn.animate.set_value(-5), run_time=2)

        c = space.arrow(B3, GREEN, width=8)
        grow(self, c)
        corners = list(product((-1, 1), repeat=3))
        edges = m.VGroup()
        for p, q in product(corners, corners):
            if p < q and sum(i != j for i, j in zip(p, q)) == 1:
                edges.add(space.line(combine(*p), combine(*q), GREEN, 2, layer=2))
        cloud = m.VGroup(*[space.dot(combine(i, j, k), GREEN, 0.06) for i, j, k in product((-1, 0, 1), (-1, 0, 1), (-1, 1)) if (i, j, k) != (0, 0, 1)])
        self.play(m.FadeIn(edges), m.FadeIn(cloud), m.FadeIn(rows[2]))
        self.play(space.turn.animate.set_value(18), run_time=3)
        three = words("una base de $\\mathbb{R}^3$: dimensión 3", size=36, color=AMBER).move_to([3.8, -0.6, 0])
        self.play(m.FadeIn(three))
        self.wait(1)

        self.play(m.FadeOut(cloud), m.FadeOut(sheet_dots), m.FadeOut(line_dots), m.FadeOut(line))
        fourth = space.arrow((2, 1, 1), RED, width=8, layer=5)
        grow(self, fourth)
        extra = tex("(2, 1, 1) = 1\\,b_1 + 0\\,b_2 + 1\\,b_3", size=40, color=RED).move_to([3.8, -1.6, 0])
        idle = words("el cuarto ya salía de los otros tres", size=30, color=MUTED).next_to(extra, m.DOWN, buff=0.25)
        self.play(m.FadeIn(extra))
        self.play(m.FadeIn(idle), space.turn.animate.set_value(-10), run_time=2.4)
        end = words("La dimensión es cuántos vectores tiene una base", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
