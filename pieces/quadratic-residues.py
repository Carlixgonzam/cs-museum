import math
import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, AMBER, RED, GREEN

P = 11


def spot(k, radius):
    angle = math.pi / 2 - 2 * math.pi * k / P
    return [-3.2 + radius * math.cos(angle), -0.4 + radius * math.sin(angle), 0]


class Room(Piece):
    def construct(self):
        title = words("Los cuadrados módulo 11", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        circle = m.Circle(radius=2.1, color=DIM, stroke_width=2).move_to([-3.2, -0.4, 0])
        labels = {k: tex(str(k), size=32, color=MUTED).move_to(spot(k, 2.55)) for k in range(P)}
        dots = m.VGroup(*[m.Dot(spot(k, 2.1), radius=0.06, color=DIM) for k in range(P)])
        self.play(m.FadeIn(title))
        self.play(m.Create(circle), m.FadeIn(dots), *[m.FadeIn(l) for l in labels.values()])

        table = m.VGroup()
        squares = set()
        for x in range(1, 6):
            r = x * x % P
            squares.add(r)
            line = tex(rf"{x}^2 \equiv {11 - x}^2 \equiv {r}", size=34, color=GREEN)
            table.add(line)
        table.arrange(m.DOWN, aligned_edge=m.LEFT, buff=0.28).move_to([3.0, 0.4, 0])
        for x, line in zip(range(1, 6), table):
            r = x * x % P
            ring = m.Circle(radius=0.3, color=GREEN).move_to(labels[r])
            self.play(m.FadeIn(line), m.Create(ring), labels[r].animate.set_color(GREEN), run_time=0.8)
        self.wait(0.8)
        others = [k for k in range(1, P) if k not in squares]
        self.play(*[labels[k].animate.set_color(RED) for k in others])
        half = words("mitad sí, mitad no", size=32).move_to([3.0, -1.6, 0])
        self.play(m.FadeIn(half))
        self.wait(2)
        legendre = tex(r"\left(\frac{a}{11}\right) = +1 \text{ en verde},\ -1 \text{ en rojo}", size=32).move_to([3.0, -2.5, 0])
        self.play(m.Write(legendre))
        end = words("Residuos cuadráticos y símbolo de Legendre", size=34).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, end))
        self.wait(4)
