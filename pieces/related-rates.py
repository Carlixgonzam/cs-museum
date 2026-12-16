import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

CORNER, GROUND, UNIT = -5.9, -2.6, 0.92


def at(x, y):
    return [CORNER + UNIT * x, GROUND + UNIT * y, 0]


class Room(Piece):
    def construct(self):
        title = words("La escalera que resbala", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        wall = m.Line(at(0, 0), at(0, 5.3), color=MUTED, stroke_width=5)
        floor = m.Line(at(0, 0), at(5.5, 0), color=MUTED, stroke_width=5)
        x = m.ValueTracker(1.4)
        now = x.get_value

        def top():
            return math.sqrt(max(25 - now() ** 2, 0))

        def speed():
            return -now() / top()

        def pointer(a, b, color):
            if math.dist(a, b) < 0.12:
                return m.Dot(a, radius=0.02, color=color)
            return m.Arrow(a, b, buff=0, color=color, stroke_width=7, tip_length=0.2, max_tip_length_to_length_ratio=0.35)

        ladder = m.always_redraw(lambda: m.Line(at(now(), 0), at(0, top()), color=ORANGE, stroke_width=10).set_z_index(3))
        five = m.always_redraw(lambda: tex("5", size=40, color=ORANGE).move_to([at(now() / 2, 0)[0] + 0.32, at(0, top() / 2)[1] + 0.28, 0]))
        feet = m.always_redraw(lambda: tex("x", size=38, color=GREEN).move_to([at(now() / 2, 0)[0], GROUND - 0.32, 0]))
        rise = m.always_redraw(lambda: tex("y", size=38, color=BLUE).move_to([CORNER - 0.35, at(0, top() / 2)[1], 0]))
        out = m.always_redraw(lambda: pointer(at(now(), 0), at(now() + 0.6, 0), GREEN).set_z_index(5))
        down = m.always_redraw(lambda: pointer(at(0, top()), at(0, top() + 0.6 * speed()), RED).set_z_index(5))
        self.play(m.FadeIn(title), m.FadeIn(wall), m.FadeIn(floor), m.FadeIn(ladder), m.FadeIn(five), m.FadeIn(feet), m.FadeIn(rise))
        tie = tex("x^2 + y^2 = 25", size=48).move_to([3.8, 2.0, 0])
        given = words("el pie se aleja a 1 metro por segundo", size=28, color=GREEN).move_to([3.8, 1.3, 0])
        self.play(m.FadeIn(tie))
        self.play(m.FadeIn(given), m.FadeIn(out))
        ask = words("¿a qué velocidad baja la punta?", size=28, color=RED).move_to([3.8, 0.8, 0])
        self.play(m.FadeIn(ask), m.FadeIn(down))
        self.wait(0.6)
        both = tex(r"2x \frac{dx}{dt} + 2y \frac{dy}{dt} = 0", size=42).move_to([3.8, 0.0, 0])
        when = words("se deriva respecto al tiempo", size=28, color=MUTED).move_to([3.8, -0.78, 0])
        self.play(m.FadeIn(both), m.FadeIn(when))
        self.wait(0.5)
        solved = tex(r"\frac{dy}{dt} = -\frac{x}{y} \frac{dx}{dt}", size=42, color=RED).move_to([3.8, -1.7, 0])
        self.play(m.FadeIn(solved))

        def report():
            return m.VGroup(tex(f"x = {now():.2f}", size=40, color=GREEN), tex(f"y = {top():.2f}", size=40, color=BLUE), tex(f"y' = {speed():.2f}", size=40, color=RED)).arrange(m.RIGHT, buff=0.45).move_to([3.8, -2.8, 0])

        live = m.always_redraw(report)
        self.play(m.FadeIn(live))
        self.play(x.animate.set_value(3), run_time=2.2, rate_func=m.linear)
        self.wait(1)
        self.play(x.animate.set_value(4), run_time=1.5, rate_func=m.linear)
        self.wait(1)
        self.play(x.animate.set_value(4.6), run_time=1.3, rate_func=m.linear)
        self.wait(1)
        end = words("El pie va siempre igual, y la punta cae cada vez más rápido", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
