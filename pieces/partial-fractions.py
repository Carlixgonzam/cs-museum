import math
import manimgx as m
from style import Piece, tex, words, MUTED, BLUE, GREEN, AMBER, RED, INK

LEFT, LOW = -7.5, -2.6
WIDE, TALL = 1.02, 2.75


def at(x, y):
    return [LEFT + WIDE * x, LOW + TALL * y, 0]


def first(x):
    return 1 / (x - 1)


def second(x):
    return 2 / (x + 2)


def both(x):
    return first(x) + second(x)


def line(f, color):
    return m.VMobject(color=color, stroke_width=5).set_points_as_corners([at(2 + 4 * k / 80, f(2 + 4 * k / 80)) for k in range(81)]).set_z_index(4)


def region(f, g, color, high=6.0):
    marks = [2 + (high - 2) * k / 80 for k in range(81)]
    return m.Polygon(*[at(x, f(x)) for x in marks], *[at(x, g(x)) for x in reversed(marks)], color=color, fill_color=color, fill_opacity=0.5, stroke_width=0)


class Room(Piece):
    def construct(self):
        title = words("Una fracción que son dos", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(at(1.35, 0), at(6.3, 0), color=MUTED, stroke_width=2), tex("2", size=32, color=MUTED).move_to(at(2, -0.12)),
                        tex("6", size=32, color=MUTED).move_to(at(6, -0.12)))
        total = line(both, INK)
        given = tex(r"\frac{3x}{(x - 1)(x + 2)}", "=", r"\frac{A}{x - 1}", "+", r"\frac{B}{x + 2}", size=40).move_to([3.8, 1.9, 0])
        given[2].set_color(AMBER)
        given[4].set_color(BLUE)
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(given[0]))
        self.play(m.Create(total), run_time=1.4)
        self.play(m.FadeIn(given[1:]))
        self.wait(0.4)
        clear = tex("3x", "=", "A(x + 2)", "+", "B(x - 1)", size=42).move_to([3.8, 0.75, 0])
        clear[2].set_color(AMBER)
        clear[4].set_color(BLUE)
        self.play(m.FadeIn(clear))
        one = tex(r"x = 1: \quad 3 = 3A, \quad A = 1", size=38, color=AMBER).move_to([3.8, 0.0, 0])
        two = tex(r"x = -2: \quad -6 = -3B, \quad B = 2", size=38, color=BLUE).move_to([3.8, -0.6, 0])
        self.play(m.FadeIn(one))
        self.wait(0.5)
        self.play(m.FadeIn(two))
        self.wait(0.5)
        low_line, low_part = line(second, BLUE), region(second, lambda x: 0, BLUE)
        self.play(m.Create(low_line), m.FadeIn(low_part), run_time=1.2)
        low_name = tex(r"\frac{2}{x + 2}", size=38).move_to(at(3.3, 0.17)).set_z_index(6)
        alone, alone_part = line(first, AMBER), region(first, lambda x: 0, AMBER)
        self.play(m.FadeIn(low_name))
        self.play(m.Create(alone), m.FadeIn(alone_part), run_time=1.2)
        self.wait(0.4)
        top_part = region(both, second, AMBER)
        top_name = tex(r"\frac{1}{x - 1}", size=34).move_to(at(2.68, 0.72)).set_z_index(6)
        self.play(m.Transform(alone, line(both, AMBER)), m.Transform(alone_part, top_part), m.FadeIn(top_name), run_time=2)
        fits = words("apiladas, dan la curva blanca", size=28, color=MUTED).move_to([3.8, -1.3, 0])
        self.play(m.FadeIn(fits), m.FadeOut(alone))
        self.wait(0.5)
        areas = tex(r"\int_2^6 \frac{3x\, dx}{(x - 1)(x + 2)} =", r"\ln 5", "+", r"2 \ln 2", r"\approx 2.996", size=33).move_to([3.8, -2.4, 0])
        areas[1].set_color(AMBER)
        areas[3].set_color(BLUE)
        self.play(m.FadeIn(areas))
        self.wait(1)
        end = words("Cada fracción sencilla se integra sola, y da un logaritmo", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
