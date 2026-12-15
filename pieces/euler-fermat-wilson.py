import math
import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, AMBER, RED, GREEN

N = 10
UNITS = [1, 3, 7, 9]


def spot(k, center, radius):
    angle = math.pi / 2 - 2 * math.pi * k / N
    return [center[0] + radius * math.cos(angle), center[1] + radius * math.sin(angle), 0]


class Room(Piece):
    def construct(self):
        title = words("Potencias de 3 módulo 10", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        center = [-3.2, -0.4, 0]
        circle = m.Circle(radius=2.0, color=DIM, stroke_width=2).move_to(center)
        marks = m.VGroup()
        for k in range(N):
            marks.add(m.Dot(spot(k, center, 2.0), radius=0.06, color=DIM))
            marks.add(tex(str(k), size=30, color=AMBER if k in UNITS else MUTED).move_to(spot(k, center, 2.45)))
        self.play(m.FadeIn(title))
        self.play(m.Create(circle), m.FadeIn(marks))
        self.wait(0.6)

        value = 1
        lines = m.VGroup()
        powers = m.VGroup()
        for e in range(1, 5):
            new = value * 3 % N
            arc = m.CurvedArrow(spot(value, center, 2.0), spot(new, center, 2.0), angle=-0.6, color=BLUE, stroke_width=3, tip_length=0.18)
            power = tex(rf"3^{e} \equiv {new}", size=38, color=AMBER if new == 1 else INK)
            lines.add(arc)
            powers.add(power)
            power.move_to([2.6, 1.8 - 0.65 * (e - 1), 0])
            self.play(m.Create(arc), m.FadeIn(power), run_time=0.9)
            value = new
        self.wait(1.5)

        count = words("vuelve al 1 tras 4 pasos, y $\\varphi(10) = 4$", size=32, color=AMBER).move_to([2.6, -1.0, 0])
        self.play(m.FadeIn(count))
        self.wait(2.5)
        euler = tex(r"\operatorname{mcd}(a, n) = 1 \;\Longrightarrow\; a^{\varphi(n)} \equiv 1 \pmod n", size=36).move_to([2.9, -2.1, 0])
        self.play(m.Write(euler))
        end = words("Teorema de Euler; Fermat es el caso $n = p$", size=34).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, end))
        self.wait(3)
