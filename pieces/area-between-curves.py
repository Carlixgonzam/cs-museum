import manimgx as m
from style import Piece, tex, words, blend, MUTED, BLUE, TEAL, GREEN, AMBER, ORANGE, RED, INK

LEFT, GROUND, WIDE, TALL, COUNT = -4.4, -2.7, 1.3, 1.1, 24
STEP = 3 / COUNT


def at(x, y):
    return [LEFT + WIDE * x, GROUND + TALL * y, 0]


def f(x):
    return x + 2


def g(x):
    return x * x


def curve(rule, low, high, color):
    return m.VMobject(color=color, stroke_width=6).set_points_as_corners([at(low + (high - low) * k / 100, rule(low + (high - low) * k / 100)) for k in range(101)]).set_z_index(4)


class Room(Piece):
    def construct(self):
        title = words("Llenar con tiras el espacio entre dos curvas", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(at(-1.5, 0), at(2.4, 0), color=MUTED, stroke_width=2), m.Line(at(0, 0), at(0, 4.3), color=MUTED, stroke_width=2))
        for value in (-1, 2):
            axes.add(tex(str(value), size=28, color=MUTED).move_to([at(value, 0)[0], GROUND - 0.3, 0]))
        top, low = curve(f, -1.4, 2.15, BLUE), curve(g, -1.4, 2.08, ORANGE)
        names = m.VGroup(tex("f(x) = x + 2", size=42, color=BLUE).move_to([2.3, 2.0, 0]), tex("g(x) = x^2", size=42, color=ORANGE).move_to([5.3, 2.0, 0]))
        self.play(m.FadeIn(title), m.FadeIn(axes))
        self.play(m.Create(top), m.Create(low), m.FadeIn(names), run_time=1.3)
        cross = tex(r"x + 2 = x^2 \ \Rightarrow \ x = -1, \ x = 2", size=38, color=MUTED).move_to([3.8, 1.2, 0])
        dots = m.VGroup(*[m.Dot(at(x, g(x)), radius=0.1, color=INK) for x in (-1, 2)]).set_z_index(6)
        self.play(m.FadeIn(cross), m.FadeIn(dots))
        self.wait(0.5)
        x = m.ValueTracker(-0.9)
        now = x.get_value
        rod = m.always_redraw(lambda: m.Line(at(now(), g(now())), at(now(), f(now())), color=AMBER, stroke_width=9).set_z_index(5))
        tall = m.always_redraw(lambda: m.VGroup(words("altura", size=30, color=MUTED), tex(f"{f(now()):.2f} - {g(now()):.2f} = {f(now()) - g(now()):.2f}", size=40, color=AMBER)).arrange(m.RIGHT, buff=0.3).move_to([3.8, 0.4, 0]))
        self.play(m.FadeIn(rod), m.FadeIn(tall))
        self.play(x.animate.set_value(1.9), run_time=2.8)
        self.play(x.animate.set_value(0.5), run_time=1.5)
        self.wait(0.5)
        strips, fallen = m.VGroup(), m.VGroup()
        for k in range(COUNT):
            a, b = -1 + k * STEP, -1 + (k + 1) * STEP
            mid = (a + b) / 2
            color = blend([BLUE, TEAL, GREEN, AMBER], (f(mid) - g(mid)) / 2.25)
            for group, base in ((strips, g(mid)), (fallen, 0)):
                height = f(mid) - g(mid)
                group.add(m.Polygon(at(a, base), at(b, base), at(b, base + height), at(a, base + height), color=color, fill_color=color, fill_opacity=0.65, stroke_width=1))
        self.play(m.FadeOut(rod), m.LaggedStart(*[m.FadeIn(strip) for strip in strips], lag_ratio=0.04), run_time=1.4)
        whole = tex(r"A = \int_{-1}^{2} \big( (x + 2) - x^2 \big)\, dx", size=42, color=GREEN).move_to([3.8, -0.6, 0])
        self.play(m.FadeIn(whole))
        self.wait(0.6)
        down = words("bajar las tiras al eje no cambia el área", size=28, color=MUTED).move_to([3.8, -1.4, 0])
        self.play(m.FadeIn(down), top.animate.set_stroke(opacity=0.3), low.animate.set_stroke(opacity=0.3), m.FadeOut(dots))
        self.play(m.LaggedStart(*[m.Transform(a, b) for a, b in zip(strips, fallen)], lag_ratio=0.03), run_time=2.2)
        hill = curve(lambda v: f(v) - g(v), -1, 2, GREEN)
        self.play(m.Create(hill), run_time=0.9)
        answer = tex(r"A = \frac{9}{2}", size=50, color=GREEN).move_to([3.8, -2.4, 0])
        self.play(m.FadeIn(answer))
        self.wait(1)
        end = words("La altura de cada tira es la curva de arriba menos la de abajo", size=34).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
