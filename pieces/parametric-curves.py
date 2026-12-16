import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

SIZE, GROUND = 0.95, 0.35
START = -2 * math.pi * SIZE


def at(x, y):
    return [START + SIZE * x, GROUND + SIZE * y, 0]


def spot(t):
    return t - math.sin(t), 1 - math.cos(t)


def reading(name, value, color, level):
    letter = tex(name, size=42, color=color).move_to([4.0, level, 0])
    equals = tex("=", size=42, color=color).move_to([4.4, level, 0])
    number = m.DecimalNumber(value, num_decimal_places=2, font_size=42, color=color).move_to([5.2, level + 0.04, 0])
    number.align_to([4.75, 0, 0], m.LEFT)
    if name == "y":
        letter.shift([0, -0.06, 0])
    return m.VGroup(letter, equals, number)


class Room(Piece):
    def construct(self):
        title = words("La huella de un punto en una rueda", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        road = m.Line(at(-1, 0), at(4 * math.pi + 1, 0), color=MUTED, stroke_width=3)
        marks = m.VGroup()
        for value, name in ((0, "0"), (2, r"2\pi"), (4, r"4\pi")):
            x = at(value * math.pi, 0)
            marks.add(m.Line([x[0], x[1] - 0.08, 0], [x[0], x[1] + 0.08, 0], color=MUTED, stroke_width=2), tex(name, size=28, color=MUTED).move_to([x[0], x[1] - 0.35, 0]))
        t = m.ValueTracker(0)
        now = t.get_value
        wheel = m.always_redraw(lambda: m.Circle(radius=SIZE, color=BLUE, stroke_width=4).move_to(at(now(), 1)))
        spokes = m.always_redraw(lambda: m.VGroup(*[m.Line(at(now(), 1), at(now() - math.sin(now() + turn), 1 - math.cos(now() + turn)), color=DIM, stroke_width=2)
                                                   for turn in (math.pi / 2, math.pi, 3 * math.pi / 2)]))
        arm = m.always_redraw(lambda: m.Line(at(now(), 1), at(*spot(now())), color=AMBER, stroke_width=5).set_z_index(4))
        hub = m.always_redraw(lambda: m.Dot(at(now(), 1), radius=0.07, color=BLUE).set_z_index(5))
        pen = m.always_redraw(lambda: m.Dot(at(*spot(now())), radius=0.12, color=GREEN).set_z_index(6))
        trail = m.always_redraw(lambda: m.VMobject(color=GREEN, stroke_width=6).set_points_as_corners(
            [at(*spot(max(now(), 0.02) * k / 200)) for k in range(201)]).set_z_index(3))
        self.play(m.FadeIn(title), m.FadeIn(road), m.FadeIn(marks), m.FadeIn(wheel), m.FadeIn(spokes), m.FadeIn(hub), m.FadeIn(arm), m.FadeIn(pen))
        self.play(m.FadeIn(trail), run_time=0.2)
        hour = m.always_redraw(lambda: reading("t", now(), INK, -1.1))
        wide = m.always_redraw(lambda: reading("x", spot(now())[0], GREEN, -1.8))
        tall = m.always_redraw(lambda: reading("y", spot(now())[1], GREEN, -2.5))
        self.play(m.FadeIn(hour), m.FadeIn(wide), m.FadeIn(tall))
        self.play(t.animate.set_value(2 * math.pi), run_time=5, rate_func=m.linear)
        rolls = words("el centro avanza lo mismo que gira la rueda", size=28, color=BLUE).move_to([-2.2, -0.95, 0])
        self.play(m.FadeIn(rolls))
        across = tex("x(t) =", "t", r"- \sin t", size=50).move_to([-2.2, -1.75, 0])
        up = tex("y(t) =", "1", r"- \cos t", size=50).move_to([-2.2, -2.5, 0])
        for part in (across, up):
            part[1].set_color(BLUE)
            part[2].set_color(AMBER)
        self.play(m.FadeIn(across), m.FadeIn(up))
        note = m.VGroup(words("centro", size=28, color=BLUE), words("más", size=28, color=MUTED), words("giro", size=28, color=AMBER)).arrange(m.RIGHT, buff=0.18).move_to([-2.2, -3.15, 0])
        self.play(m.FadeIn(note))
        self.wait(0.4)
        self.play(t.animate.set_value(4 * math.pi), run_time=6, rate_func=m.linear)
        self.wait(0.6)
        end = words("Dos funciones del tiempo dibujan una sola curva: la cicloide", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
