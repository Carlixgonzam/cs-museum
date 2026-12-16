import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

MIDDLE, LOW = -3.5, -2.2
UNIT = 1.3


def at(x, y):
    return [MIDDLE + UNIT * x, LOW + UNIT * y, 0]


def hang(x):
    return math.cosh(x) - 1


class Room(Piece):
    def construct(self):
        title = words("¿Cuánto cable cuelga entre dos postes?", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        posts = m.VGroup(*[m.Line(at(x, -0.45), at(x, hang(2)), color=DIM, stroke_width=7) for x in (-2, 2)], m.Line(at(-2.4, -0.45), at(2.4, -0.45), color=DIM, stroke_width=3))
        cable = m.VMobject(color=INK, stroke_width=5).set_points_as_corners([at(-2 + 4 * k / 100, hang(-2 + 4 * k / 100)) for k in range(101)])
        rule = tex(r"y = \cosh x, \quad -2 \le x \le 2", size=40).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(posts))
        self.play(m.Create(cable), m.FadeIn(rule), run_time=1.5)
        shown = None
        for n in (1, 2, 4, 8, 32):
            marks = [-2 + 4 * k / n for k in range(n + 1)]
            spots = [(x, hang(x)) for x in marks]
            size = sum(math.dist(p, q) for p, q in zip(spots, spots[1:]))
            chain = m.VGroup(*[m.Line(at(*p), at(*q), color=AMBER, stroke_width=5) for p, q in zip(spots, spots[1:])])
            if n < 32:
                chain.add(*[m.Dot(at(*p), radius=0.08, color=AMBER) for p in spots])
            chain.set_z_index(4)
            label = words("1 segmento" if n == 1 else f"{n} segmentos", size=32, color=MUTED).move_to([3.8, 1.2, 0])
            value = m.DecimalNumber(size, num_decimal_places=3, font_size=58, color=AMBER).move_to([3.8, 0.5, 0])
            if shown:
                self.play(*[m.FadeOut(part) for part in shown], m.FadeIn(chain), m.FadeIn(label), m.FadeIn(value), run_time=0.7)
            else:
                self.play(m.FadeIn(chain), m.FadeIn(label), m.FadeIn(value), run_time=0.7)
            self.wait(0.7)
            shown = (chain, label, value)
            if n == 4:
                p, q = spots[3], spots[4]
                legs = m.VGroup(m.Line(at(*p), at(q[0], p[1]), color=BLUE, stroke_width=6), m.Line(at(q[0], p[1]), at(*q), color=RED, stroke_width=6)).set_z_index(5)
                tags = m.VGroup(tex("dx", size=36, color=BLUE).move_to(at(p[0] + 0.5, p[1] - 0.2)), tex("dy", size=36, color=RED).move_to(at(q[0] + 0.3, p[1] + 1.1)),
                                tex("ds", size=36, color=AMBER).move_to(at(p[0] + 0.28, p[1] + 1.25)))
                small = tex("ds", r"= \sqrt{dx^2 + dy^2}", "= \\sqrt{1 + f'(x)^2}\\, dx", size=35).move_to([3.8, -0.7, 0])
                small[0].set_color(AMBER)
                self.play(m.FadeIn(legs), m.FadeIn(tags), m.FadeIn(small))
                self.wait(1.4)
                self.play(m.FadeOut(legs), m.FadeOut(tags), run_time=0.5)
        whole = tex(r"\int_{-2}^{2} \sqrt{1 + \sinh^2 x}\, dx = \int_{-2}^{2} \cosh x\, dx", size=38, color=GREEN).move_to([3.8, -1.8, 0])
        result = tex(r"= 2 \sinh 2 \approx 7.254", size=44, color=GREEN).move_to([3.8, -2.8, 0])
        self.play(m.FadeIn(whole))
        self.play(m.FadeIn(result))
        self.wait(0.8)
        end = words("La longitud es el límite de las poligonales", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
