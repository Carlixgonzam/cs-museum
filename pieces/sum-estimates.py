import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

LEFT, WIDE, HIGH, STEP = -6.0, 5.0, 2.0, 0.5
GOAL = math.pi ** 2 / 6


def total(n):
    return sum(1 / k ** 2 for k in range(1, n + 1))


def at(value, row):
    return [LEFT + WIDE * (value - 1), HIGH - STEP * row, 0]


class Room(Piece):
    def construct(self):
        title = words("Encerrar una suma infinita", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        ruler = m.VGroup(m.Line(at(1, 10), at(2, 10), color=MUTED, stroke_width=2))
        for value in (1, 1.25, 1.5, 1.75, 2):
            ruler.add(m.Line([at(value, 10)[0], at(1, 10)[1] - 0.08, 0], [at(value, 10)[0], at(1, 10)[1] + 0.08, 0], color=MUTED, stroke_width=2),
                      tex(f"{value:g}", size=26, color=MUTED).move_to([at(value, 10)[0], at(1, 10)[1] - 0.32, 0]))
        rule = tex(r"s = \sum_{n=1}^{\infty} \frac{1}{n^2}", size=46).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(ruler), m.FadeIn(rule))
        part = words("sumar los primeros $n$ términos se queda corto", size=28, color=BLUE).move_to([3.8, 1.2, 0])
        self.play(m.FadeIn(part))
        dots = []
        for n in range(1, 10):
            dot = m.Dot(at(total(n), n - 0.5), radius=0.08, color=BLUE).set_z_index(4)
            name = tex(str(n), size=26, color=MUTED).move_to([LEFT - 0.35, at(1, n - 0.5)[1], 0])
            dots.append(dot)
            self.play(m.FadeIn(dot), m.FadeIn(name), run_time=0.28)
        self.wait(0.4)
        tail = tex(r"\int_{n+1}^{\infty} \frac{dx}{x^2}", r"\le s - s_n \le", r"\int_n^{\infty} \frac{dx}{x^2}", size=40).move_to([3.8, 0.35, 0])
        tail[0].set_color(AMBER)
        tail[2].set_color(AMBER)
        left = words("lo que falta queda entre dos áreas", size=28, color=MUTED).move_to([3.8, -0.4, 0])
        self.play(m.FadeIn(tail), m.FadeIn(left))
        self.wait(0.6)
        short = tex(r"s_n + \frac{1}{n + 1} \ \le \ s \ \le \ s_n + \frac{1}{n}", size=42, color=AMBER).move_to([3.8, -1.2, 0])
        self.play(m.FadeIn(short))
        ranges = []
        for n in range(1, 10):
            ranges.append(m.Line(at(total(n) + 1 / (n + 1), n - 0.5), at(total(n) + 1 / n, n - 0.5), color=AMBER, stroke_width=10).set_z_index(3))
        self.play(m.LaggedStart(*[m.FadeIn(part) for part in ranges], lag_ratio=0.35), run_time=3)
        line = m.DashedLine(at(GOAL, 0), at(GOAL, 10), color=GREEN, stroke_width=3).set_z_index(5)
        self.play(m.Create(line))
        ten = total(10)
        near = tex(rf"n = 10: \quad {ten + 1 / 11:.4f} \le s \le {ten + 1 / 10:.4f}", size=38).move_to([3.8, -2.1, 0])
        self.play(m.FadeIn(near))
        exact = tex(r"s = \frac{\pi^2}{6} \approx 1.6449", size=40, color=GREEN).move_to([3.8, -3.0, 0])
        self.play(m.FadeIn(exact))
        self.wait(1)
        end = words("Diez términos y dos integrales dan dos decimales seguros", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
