import math
import manimgx as m
from style import Piece, blend, tex, words, MUTED, DIM, DEEP, TEAL, BLUE, GREEN, AMBER, RED, INK

LEFT, LOW, UNIT = -6.2, -1.5, 1.12
TOP, FLOOR = 3.4, -1.2


def at(x, y):
    return [LEFT + UNIT * x, LOW + UNIT * y, 0]


def answer(c):
    return lambda x: x - 1 + c * math.exp(-x)


def road(f, color, width=5):
    marks = [4.6 * k / 160 for k in range(161)]
    return m.VMobject(color=color, stroke_width=width).set_points_as_corners([at(x, f(x)) for x in marks if FLOOR <= f(x) <= TOP]).set_z_index(3)


class Room(Piece):
    def construct(self):
        title = words("Multiplicar para completar una derivada", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(at(0, 0), at(4.8, 0), color=MUTED, stroke_width=2), m.Line(at(0, FLOOR), at(0, TOP), color=MUTED, stroke_width=2),
                        tex("x", size=32, color=MUTED).move_to(at(4.95, 0)), tex("y", size=32, color=MUTED).move_to(at(-0.25, TOP)))
        marks = m.VGroup()
        for i in range(14):
            for j in range(13):
                x, y = 0.2 + i * 0.34, FLOOR + 0.15 + j * 0.36
                pace = x - y
                size = math.hypot(1, pace)
                dx, dy = 0.12 / size, 0.12 * pace / size
                marks.add(m.Line(at(x - dx, y - dy), at(x + dx, y + dy), color=blend((DIM, DEEP, TEAL), min(abs(pace) / 3, 1)), stroke_width=3))
        rule = tex("y' + y = x", size=50).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(marks), m.FadeIn(rule))
        self.wait(0.6)
        times = tex("e^x", "y' +", "e^x", "y =", "e^x", "x", size=48).move_to([3.8, 1.2, 0])
        for k in (0, 2, 4):
            times[k].set_color(AMBER)
        note = words("el factor integrante: $e^{\\int 1\\, dx} = e^x$", size=28, color=AMBER).move_to([3.8, 0.55, 0])
        self.play(m.FadeIn(times))
        self.play(m.FadeIn(note))
        self.wait(0.8)
        packed = tex("(e^x y)'", "= x e^x", size=48).move_to([3.8, -0.3, 0])
        packed[0].set_color(GREEN)
        why = words("el lado izquierdo es la derivada de un producto", size=27, color=MUTED).move_to([3.8, -0.9, 0])
        self.play(m.FadeIn(packed))
        self.play(m.FadeIn(why))
        self.wait(0.8)
        done = tex("y = x - 1", "+ C e^{-x}", size=48).move_to([3.8, -1.9, 0])
        done[0].set_color(BLUE)
        done[1].set_color(GREEN)
        base = road(answer(0), BLUE, 6)
        self.play(m.FadeIn(done))
        self.play(m.Create(base), run_time=1.2)
        family = [road(answer(c), GREEN, 4) for c in (4, 3, 2, 1, -0.15)]
        self.play(m.LaggedStart(*[m.Create(part) for part in family], lag_ratio=0.25), run_time=3.2)
        fade = words("esa parte se apaga cuando $x$ crece", size=28, color=MUTED).move_to([3.8, -2.6, 0])
        self.play(m.FadeIn(fade))
        self.wait(1)
        end = words("El factor integrante convierte el lado izquierdo en una sola derivada", size=34).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
