import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, TEAL, GREEN, AMBER, ORANGE, RED, INK

MIDDLE = (-3.5, -0.4)
WIDE, TALL = 0.42, 1.0


def at(x, y):
    return [MIDDLE[0] + WIDE * x, MIDDLE[1] + TALL * y, 0]


def partial(x, degree):
    return sum((-1) ** k * x ** (2 * k + 1) / math.factorial(2 * k + 1) for k in range((degree + 1) // 2))


def drawn(degree, color):
    side = []
    for k in range(321):
        x = 7.3 * k / 320
        y = partial(x, degree)
        if abs(y) > 2.45:
            break
        side.append((x, y))
    points = [(-x, -y) for x, y in reversed(side)] + side[1:]
    return m.VMobject(color=color, stroke_width=5).set_points_as_corners([at(x, y) for x, y in points]).set_z_index(4)


class Room(Piece):
    def construct(self):
        title = words("Construir el seno con polinomios", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(at(-7.4, 0), at(7.4, 0), color=DIM, stroke_width=2), m.Line(at(0, -2.5), at(0, 2.5), color=DIM, stroke_width=2))
        for value, name in ((-2 * math.pi, r"-2\pi"), (-math.pi, r"-\pi"), (math.pi, r"\pi"), (2 * math.pi, r"2\pi")):
            axes.add(m.Line(at(value, -0.07), at(value, 0.07), color=MUTED, stroke_width=2), tex(name, size=26, color=MUTED).move_to(at(value + (0.55 if value == math.pi else 0), -1.5)))
        wave = m.VMobject(color=INK, stroke_width=4).set_points_as_corners([at(-7.3 + 14.6 * k / 240, math.sin(-7.3 + 14.6 * k / 240)) for k in range(241)]).set_z_index(3)
        goal = tex(r"\sin x", size=46).move_to([3.8, 2.2, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes))
        self.play(m.Create(wave), m.FadeIn(goal), run_time=1.6)
        near = words("solo se usan las derivadas en $x = 0$", size=30, color=MUTED).move_to([3.8, 1.55, 0])
        self.play(m.FadeIn(near))
        series = tex("x", r"- \frac{x^3}{3!}", r"+ \frac{x^5}{5!}", r"- \frac{x^7}{7!}", r"+ \frac{x^9}{9!}", r"- \cdots", size=40).move_to([3.8, 0.6, 0])
        colors = [RED, ORANGE, AMBER, GREEN, TEAL, BLUE, BLUE, BLUE]
        shown = grade = None
        line = m.DashedLine(at(3, -2.45), at(3, 2.45), color=MUTED, stroke_width=2)
        ask = words("en $x = 3$ el polinomio vale", size=30, color=MUTED).move_to([3.8, -1.0, 0])
        real = words("y el seno, $0.14112$", size=30, color=MUTED).move_to([3.8, -2.2, 0])
        self.play(m.FadeIn(line), m.FadeIn(ask), m.FadeIn(real))
        for k, degree in enumerate((1, 3, 5, 7, 9, 11, 13, 15)):
            curve = drawn(degree, colors[k])
            label = words(f"grado {degree}", size=32, color=colors[k]).move_to([3.8, -0.3, 0])
            value = m.DecimalNumber(partial(3, degree), num_decimal_places=5, font_size=54, color=colors[k]).move_to([3.8, -1.6, 0])
            extra = []
            if k < 6:
                series[k].set_color(colors[k])
                extra.append(m.FadeIn(series[k]))
            if shown:
                self.play(m.ReplacementTransform(shown, curve), m.FadeOut(grade, run_time=0.3), m.FadeIn(label), m.FadeIn(value), *extra, run_time=1.1)
            else:
                self.play(m.Create(curve), m.FadeIn(label), m.FadeIn(value), *extra, run_time=1.2)
            shown, grade = curve, m.VGroup(label, value)
            self.wait(0.6 if k < 5 else 0.3)
        law = tex(r"f(x) = \sum_{n=0}^{\infty} \frac{f^{(n)}(a)}{n!} (x - a)^n", size=40, color=GREEN).move_to([3.8, -3.1, 0])
        self.play(m.FadeIn(law))
        self.wait(0.8)
        end = words("Cada término nuevo alarga el tramo donde coinciden", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
