import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

LEFT, LOW, WIDE, TALL = -5.6, -2.5, 1.75, 0.78


def at(x, y):
    return [LEFT + WIDE * x, LOW + TALL * y, 0]


def f(x):
    return x * x


class Room(Piece):
    def construct(self):
        title = words("De la secante a la tangente", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(at(-0.5, 0), at(2.7, 0), color=MUTED, stroke_width=2), m.Line(at(0, -0.5), at(0, 6.4), color=MUTED, stroke_width=2))
        curve = m.VMobject(color=BLUE, stroke_width=6).set_points_as_corners([at(-0.5 + 3.0 * k / 120, f(-0.5 + 3.0 * k / 120)) for k in range(121)]).set_z_index(2)
        rule = tex("f(x) = x^2, \\quad a = 1", size=44).move_to([3.8, 2.0, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(rule))
        self.play(m.Create(curve), run_time=1.2)
        h = m.ValueTracker(1.4)
        step = h.get_value
        slope = lambda: 2 + step()

        def through():
            s = slope()
            low = max(-0.5, 1 - 1.4 / s)
            high = min(2.7, 1 + 5.2 / s)
            return m.Line(at(low, 1 + s * (low - 1)), at(high, 1 + s * (high - 1)), color=AMBER, stroke_width=5).set_z_index(3)

        secant = m.always_redraw(through)
        fixed = m.Dot(at(1, 1), radius=0.12, color=INK).set_z_index(6)
        moving = m.always_redraw(lambda: m.Dot(at(1 + step(), f(1 + step())), radius=0.1, color=INK).set_z_index(5))
        run = m.always_redraw(lambda: m.Line(at(1, 1), at(1 + step(), 1), color=GREEN, stroke_width=5))
        rise = m.always_redraw(lambda: m.Line(at(1 + step(), 1), at(1 + step(), f(1 + step())), color=RED, stroke_width=5))
        ratio = tex(r"\frac{f(1 + h) - f(1)}{h}", size=46).move_to([3.8, 0.85, 0])
        self.play(m.FadeIn(fixed), m.FadeIn(moving), m.FadeIn(secant))
        self.play(m.FadeIn(run), m.FadeIn(rise), m.FadeIn(ratio))
        names = m.VGroup(words("$h$", size=34, color=GREEN).move_to([2.3, -0.2, 0]), words("pendiente", size=30, color=AMBER).move_to([4.9, -0.2, 0]))
        width = m.always_redraw(lambda: m.DecimalNumber(step(), num_decimal_places=3, font_size=48, color=GREEN).move_to([2.3, -0.75, 0]))
        tilt = m.always_redraw(lambda: m.DecimalNumber(slope(), num_decimal_places=3, font_size=48, color=AMBER).move_to([4.9, -0.75, 0]))
        self.play(m.FadeIn(names), m.FadeIn(width), m.FadeIn(tilt))
        self.wait(0.6)
        for goal, pace in ((0.7, 1.4), (0.25, 1.4), (0.05, 1.4), (0.001, 1.4)):
            self.play(h.animate.set_value(goal), run_time=pace)
            self.wait(0.25)
        work = tex(r"\frac{(1 + h)^2 - 1}{h} = \frac{2h + h^2}{h} = 2 + h", size=40).move_to([3.8, -1.75, 0])
        self.play(m.FadeIn(work))
        self.wait(0.7)
        answer = tex(r"f'(1) = \lim_{h \to 0}\,(2 + h) = 2", size=46, color=AMBER).move_to([3.8, -2.85, 0])
        self.play(m.FadeIn(answer))
        self.wait(1.2)
        end = words("La derivada es la pendiente a la que llegan las secantes", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
