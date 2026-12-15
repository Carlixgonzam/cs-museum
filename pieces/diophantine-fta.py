import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, AMBER, RED, GREEN

UNIT = 0.42
ORIGIN = [-3.2, -0.6, 0]
XS = range(-6, 9)
YS = range(-5, 7)


def at(x, y):
    return [ORIGIN[0] + x * UNIT, ORIGIN[1] + y * UNIT, 0]


class Room(Piece):
    def construct(self):
        title = words("¿Qué puntos enteros hay sobre la recta $3x + 5y = 7$?", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        grid = m.VGroup(*[m.Dot(at(x, y), radius=0.035, color=DIM) for x in XS for y in YS])
        axes = m.VGroup(
            m.Line(at(XS[0], 0), at(XS[-1], 0), color=DIM, stroke_width=2),
            m.Line(at(0, YS[0]), at(0, YS[-1]), color=DIM, stroke_width=2),
        )
        self.play(m.FadeIn(title))
        self.play(m.FadeIn(grid), m.Create(axes))
        line = m.Line(at(-6, 5), at(8.0, -3.4), color=BLUE, stroke_width=3)
        self.play(m.Create(line))
        self.wait(0.8)

        first = m.Dot(at(-1, 2), radius=0.11, color=AMBER)
        seed = tex(r"3(-1) + 5(2) = 7", size=38, color=AMBER).move_to([3.4, 1.8, 0])
        self.play(m.FadeIn(first, scale=0.4), m.Write(seed))
        self.wait(1)

        step = tex(r"(x, y) \to (x + 5,\ y - 3)", size=38, color=TEAL).move_to([3.4, 0.9, 0])
        self.play(m.Write(step))
        points = m.VGroup(first)
        for k in [1, -1]:
            hop = m.Arrow(at(-1, 2), at(-1 + 5 * k, 2 - 3 * k), buff=0.12, color=TEAL, stroke_width=3)
            dot = m.Dot(at(-1 + 5 * k, 2 - 3 * k), radius=0.11, color=AMBER)
            self.play(m.GrowArrow(hop), run_time=0.8)
            self.play(m.FadeIn(dot, scale=0.4), m.FadeOut(hop), run_time=0.5)
            points.add(dot)
        self.wait(0.8)
        family = tex(r"x = -1 + 5t,\quad y = 2 - 3t", size=38).move_to([3.4, -0.1, 0])
        self.play(m.Write(family))
        self.wait(1)
        rule = words("Hay solución si y solo si $\\operatorname{mcd}(a,b) \\mid c$", size=30, color=GREEN).move_to([3.3, -1.2, 0])
        self.play(m.FadeIn(rule))
        self.wait(3)
