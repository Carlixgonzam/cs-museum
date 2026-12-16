import math
import manimgx as m
from style import Piece, blend, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, ORANGE, INK

LEFT, LOW = -6.2, -2.8
WIDE, TALL = 0.165, 0.055
ROOM, RATE = 20, 0.1


def at(t, degrees):
    return [LEFT + WIDE * t, LOW + TALL * degrees, 0]


def cooled(start):
    return lambda t: ROOM + (start - ROOM) * math.exp(-RATE * t)


class Room(Piece):
    def construct(self):
        title = words("Un café que se enfría", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(at(0, 0), at(31, 0), color=MUTED, stroke_width=2), m.Line(at(0, 0), at(0, 98), color=MUTED, stroke_width=2))
        for value in (10, 20, 30):
            axes.add(m.Line(at(value, -1.5), at(value, 1.5), color=MUTED, stroke_width=2), tex(str(value), size=28, color=MUTED).move_to(at(value, -6)))
        axes.add(words("minutos", size=26, color=MUTED).move_to(at(25, -6)), tex("90", size=28, color=MUTED).move_to(at(-2.2, 90)), tex("20", size=28, color=MUTED).move_to(at(-2.2, 20)))
        ambient = m.DashedLine(at(0, ROOM), at(31, ROOM), color=BLUE, stroke_width=3)
        air = words("el aire, a 20 grados", size=26, color=BLUE).move_to(at(22, 13))
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(ambient), m.FadeIn(air))
        idea = words("mientras más caliente, más rápido se enfría", size=28, color=MUTED).move_to([3.8, 2.2, 0])
        rule = tex("T'", "= -k", "(T - 20)", size=50).move_to([3.8, 1.45, 0])
        rule[0].set_color(AMBER)
        rule[2].set_color(RED)
        self.play(m.FadeIn(idea))
        self.play(m.FadeIn(rule))
        now = m.ValueTracker(0)
        coffee = cooled(90)

        def trail():
            end = max(now.get_value(), 0.05)
            pieces = m.VGroup()
            for k in range(40):
                a, b = end * k / 40, end * (k + 1) / 40
                share = (coffee((a + b) / 2) - ROOM) / 70
                pieces.add(m.Line(at(a, coffee(a)), at(b, coffee(b)), color=blend((BLUE, ORANGE, RED), share), stroke_width=7))
            return pieces.set_z_index(3)

        def drop():
            t = now.get_value()
            return m.Line(at(t, ROOM), at(t, coffee(t)), color=RED, stroke_width=4).set_z_index(2)

        def slope():
            t = now.get_value()
            pace = -RATE * (coffee(t) - ROOM)
            size = math.hypot(WIDE, TALL * pace)
            step = 0.95 / size
            return m.Line(at(t - step * 0.5, coffee(t) - pace * step * 0.5), at(t + step, coffee(t) + pace * step), color=AMBER, stroke_width=4).set_z_index(4)

        path, gap, tangent = m.always_redraw(trail), m.always_redraw(drop), m.always_redraw(slope)
        dot = m.always_redraw(lambda: m.Dot(at(now.get_value(), coffee(now.get_value())), radius=0.11, color=INK).set_z_index(5))
        left = m.VGroup(words("diferencia con el aire", size=28, color=RED).move_to([2.35, 0.5, 0]), words("grados por minuto", size=28, color=AMBER).move_to([5.45, 0.5, 0]))
        one = m.always_redraw(lambda: m.DecimalNumber(coffee(now.get_value()) - ROOM, num_decimal_places=1, font_size=50, color=RED).move_to([2.35, -0.1, 0]))
        two = m.always_redraw(lambda: m.DecimalNumber(-RATE * (coffee(now.get_value()) - ROOM), num_decimal_places=2, font_size=50, color=AMBER).move_to([5.45, -0.1, 0]))
        self.play(*[m.FadeIn(part) for part in (path, gap, tangent, dot, left, one, two)])
        self.wait(0.6)
        self.play(now.animate.set_value(30), run_time=5.5, rate_func=m.linear)
        self.play(m.FadeOut(gap), m.FadeOut(tangent), m.FadeOut(dot), run_time=0.5)
        answer = tex("T(t) = 20 + C e^{-kt}", size=46, color=GREEN).move_to([3.8, -1.2, 0])
        family = m.VGroup()
        for start in (5, 35, 50, 65, 78):
            road = cooled(start)
            family.add(m.VMobject(color=DIM, stroke_width=4).set_points_as_corners([at(30 * k / 60, road(30 * k / 60)) for k in range(61)]))
        self.play(m.FadeIn(answer), m.LaggedStart(*[m.Create(part) for part in family], lag_ratio=0.2), run_time=2)
        many = words("hay una solución por cada $C$", size=28, color=MUTED).move_to([3.8, -1.8, 0])
        self.play(m.FadeIn(many))
        self.wait(0.6)
        pick = tex(r"T(0) = 90 \ \Rightarrow \ C = 70", size=44).move_to([3.8, -2.7, 0])
        start = m.Dot(at(0, 90), radius=0.13, color=GREEN).set_z_index(6)
        self.play(m.FadeIn(pick), m.FadeIn(start))
        self.wait(0.8)
        end = words("La ecuación da la familia; la condición inicial escoge una", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
