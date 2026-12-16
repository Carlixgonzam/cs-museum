import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

LEFT, LOW, SIZE = -6.55, -1.4, 0.97


def at(x, y):
    return [LEFT + SIZE * x, LOW + SIZE * y, 0]


def spot(t):
    return t - math.sin(t), 1 - math.cos(t)


def stretch(low, high):
    return [at(*spot(low + (high - low) * k / 80)) for k in range(81)]


def arc(low, high):
    return [at(math.pi + math.cos(low + (high - low) * k / 80), 1 + math.sin(low + (high - low) * k / 80)) for k in range(81)]


def filled(points, color):
    return m.Polygon(*points, color=color, fill_color=color, fill_opacity=0.5, stroke_width=0)


class Room(Piece):
    def construct(self):
        title = words("Pendiente y área de una cicloide", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        base = m.Line(at(-0.1, 0), at(2 * math.pi + 0.1, 0), color=MUTED, stroke_width=3)
        curve = m.VMobject(color=INK, stroke_width=5).set_points_as_corners(stretch(0, 2 * math.pi)).set_z_index(4)
        rule = tex(r"x = t - \sin t, \quad y = 1 - \cos t", size=40).move_to([3.8, 2.0, 0])
        self.play(m.FadeIn(title), m.FadeIn(base), m.FadeIn(rule))
        self.play(m.Create(curve), run_time=1.5)
        slope = tex(r"\frac{dy}{dx} = \frac{dy/dt}{dx/dt} = \frac{\sin t}{1 - \cos t}", size=42, color=AMBER).move_to([3.8, 0.95, 0])
        self.play(m.FadeIn(slope))
        t = m.ValueTracker(0.9)
        now = t.get_value

        def touch():
            x, y = spot(now())
            angle = math.atan2(math.sin(now()), 1 - math.cos(now()))
            dx, dy = 1.1 * math.cos(angle), 1.1 * math.sin(angle)
            return m.Line(at(x - dx, y - dy), at(x + dx, y + dy), color=AMBER, stroke_width=5).set_z_index(5)

        tangent = m.always_redraw(touch)
        dot = m.always_redraw(lambda: m.Dot(at(*spot(now())), radius=0.1, color=INK).set_z_index(6))
        value = m.always_redraw(lambda: m.DecimalNumber(math.sin(now()) / (1 - math.cos(now())), num_decimal_places=2, include_sign=True, font_size=46, color=AMBER).move_to([3.8, 0.0, 0]))
        self.play(m.FadeIn(tangent), m.FadeIn(dot), m.FadeIn(value))
        self.play(t.animate.set_value(2 * math.pi - 0.9), run_time=4.5)
        self.play(t.animate.set_value(math.pi), run_time=1.5)
        flat = words("en lo más alto, la pendiente es cero", size=28, color=MUTED).move_to([3.8, -0.55, 0])
        self.play(m.FadeIn(flat))
        self.wait(0.8)
        self.play(m.FadeOut(tangent), m.FadeOut(dot), m.FadeOut(value), m.FadeOut(flat))
        strips = m.VGroup()
        for k in range(40):
            low, high = 2 * math.pi * k / 40, 2 * math.pi * (k + 1) / 40
            one, two = spot(low)[0], spot(high)[0]
            height = 1 - math.cos((low + high) / 2)
            strips.add(m.Polygon(at(one, 0), at(two, 0), at(two, height), at(one, height), color=GREEN, fill_color=GREEN, fill_opacity=0.45, stroke_width=1))
        area = tex(r"\int y\, dx = \int_0^{2\pi} (1 - \cos t)^2\, dt = 3\pi", size=40, color=GREEN).move_to([3.8, -0.45, 0])
        self.play(m.LaggedStart(*[m.FadeIn(part) for part in strips], lag_ratio=0.06), m.FadeIn(area), run_time=2)
        self.wait(0.8)
        middle = filled(arc(0, 2 * math.pi), BLUE)
        rim = m.Circle(radius=SIZE, color=BLUE, stroke_width=4).move_to(at(math.pi, 1)).set_z_index(5)
        before = filled(stretch(0, math.pi) + arc(math.pi / 2, 3 * math.pi / 2), GREEN)
        after = filled(arc(-math.pi / 2, math.pi / 2) + stretch(math.pi, 2 * math.pi), GREEN)
        self.play(m.FadeOut(strips), m.FadeIn(middle), m.FadeIn(before), m.FadeIn(after), m.FadeIn(rim), run_time=1.2)
        names = [tex(r"\pi", size=48).move_to(at(x, y)).set_z_index(7) for x, y in ((1.45, 0.6), (math.pi, 1), (2 * math.pi - 1.45, 0.6))]
        for name in names:
            self.play(m.FadeIn(name), run_time=0.5)
        equal = words("cada pedazo mide lo mismo que la rueda", size=28, color=MUTED).move_to([3.8, -1.3, 0])
        self.play(m.FadeIn(equal))
        total = tex(r"\pi + \pi + \pi = 3\pi", size=46).move_to([3.8, -2.1, 0])
        self.play(m.FadeIn(total))
        self.wait(1)
        end = words("Un arco de cicloide encierra tres veces la rueda que lo dibuja", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
