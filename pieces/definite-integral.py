import math
import manimgx as m
from style import Piece, tex, words, MUTED, BLUE, GREEN, RED, AMBER, INK

LEFT, GROUND, WIDE, TALL = -6.0, -1.1, 1.5, 0.32


def at(x, y):
    return [LEFT + WIDE * x, GROUND + TALL * y, 0]


def f(x):
    return x ** 3 - 6 * x


def bars(count):
    step = 3 / count
    group = m.VGroup()
    for k in range(1, count + 1):
        height = f(k * step)
        if abs(height) < 1e-9:
            continue
        color = GREEN if height > 0 else RED
        group.add(m.Polygon(at((k - 1) * step, 0), at(k * step, 0), at(k * step, height), at((k - 1) * step, height), color=color, fill_color=color, fill_opacity=0.5, stroke_width=max(0.5, 12 / count)))
    return group


def total(count):
    step = 3 / count
    return sum(f(k * step) for k in range(1, count + 1)) * step


def region(low, high, color):
    points = [at(low + (high - low) * k / 80, f(low + (high - low) * k / 80)) for k in range(81)]
    return m.Polygon(at(low, 0), *points, at(high, 0), color=color, fill_color=color, fill_opacity=0.5, stroke_width=0)


class Room(Piece):
    def construct(self):
        title = words("Sumar rectángulos con signo", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(at(-0.1, 0), at(3.2, 0), color=MUTED, stroke_width=2), m.Line(at(0, -6), at(0, 9.3), color=MUTED, stroke_width=2))
        for value in (1, 2, 3):
            axes.add(tex(str(value), size=26, color=MUTED).move_to([at(value, 0)[0], GROUND + (0.27 if value < 3 else -0.27), 0]))
        curve = m.VMobject(color=INK, stroke_width=6).set_points_as_corners([at(k / 40, f(k / 40)) for k in range(121)]).set_z_index(4)
        rule = tex("f(x) = x^3 - 6x", size=46).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(rule))
        self.play(m.Create(curve), run_time=1.2)
        shape = tex(r"\sum_{i=1}^{n} f(x_i)\, \Delta x", size=44).move_to([3.8, 1.0, 0])
        boxes = bars(6)
        self.play(m.FadeIn(shape), m.LaggedStart(*[m.FadeIn(box) for box in boxes], lag_ratio=0.2), run_time=1.4)
        up = words("sobre el eje suma", size=30, color=GREEN).move_to([2.35, -0.05, 0])
        down = words("bajo el eje resta", size=30, color=RED).move_to([5.25, -0.05, 0])
        self.play(m.FadeIn(up), m.FadeIn(down))

        def report(count):
            return m.VGroup(tex(f"n = {count}", size=40, color=MUTED).move_to([2.35, -0.85, 0]), tex(f"{total(count):.4f}", size=46, color=AMBER).move_to([5.25, -0.85, 0]))

        shown = report(6)
        self.play(m.FadeIn(shown))
        self.wait(0.7)
        for count in (12, 24, 48, 96):
            fresh, line = bars(count), report(count)
            self.remove(shown)
            self.add(line)
            self.play(m.FadeOut(boxes), m.FadeIn(fresh), run_time=0.8)
            self.wait(0.6)
            boxes, shown = fresh, line
        turn = math.sqrt(6)
        under, over = region(0, turn, RED), region(turn, 3, GREEN)
        low = tex("-9", size=44, color=INK).move_to([at(1.35, 0)[0], at(0, -2.6)[1], 0]).set_z_index(6)
        high = tex("2.25", size=36, color=GREEN).move_to([at(2.45, 0)[0] - 0.15, at(0, 4)[1], 0]).set_z_index(6)
        self.play(m.FadeOut(boxes), m.FadeIn(under), m.FadeIn(over), m.FadeIn(low), m.FadeIn(high))
        answer = tex(r"\int_0^3 (x^3 - 6x)\, dx", "= 2.25 - 9 = -6.75", size=40, color=AMBER).arrange(m.DOWN, buff=0.25).move_to([3.8, -2.3, 0])
        self.play(m.FadeIn(answer))
        self.wait(1.2)
        end = words("La integral es el límite de las sumas, y puede ser negativa", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
