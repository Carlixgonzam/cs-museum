import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, DEEP, INK

LEFT, GROUND, WIDE, TALL = -6.1, -1.35, 1.15, 0.8


def at(t, s):
    return [LEFT + WIDE * t, GROUND + TALL * s, 0]


def place(t, start):
    return 2 * t - t * t / 2 + start


def road(start, color, width):
    return m.VMobject(color=color, stroke_width=width).set_points_as_corners([at(k / 20, place(k / 20, start)) for k in range(81)])


class Room(Piece):
    def construct(self):
        title = words("De la velocidad a la posición", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(at(-0.1, 0), at(4.25, 0), color=MUTED, stroke_width=2), m.Line(at(0, -2.2), at(0, 4.2), color=MUTED, stroke_width=2),
                        tex("t", size=34, color=MUTED).move_to([at(4.25, 0)[0] + 0.2, GROUND, 0]), tex("s", size=34, color=MUTED).move_to([LEFT - 0.28, at(0, 4.1)[1], 0]))
        given = tex("v(t) = 2 - t", size=48, color=AMBER).move_to([3.8, 2.0, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(given))
        ticks = m.VGroup()
        for i in range(17):
            for j in range(-4, 9):
                t, s = i / 4, j / 2
                slope = (2 - t) * TALL / WIDE
                run = 0.11 / math.hypot(1, slope)
                x, y, _ = at(t, s)
                ticks.add(m.Line([x - run, y - slope * run, 0], [x + run, y + slope * run, 0], color=DEEP, stroke_width=3))
        hint = words("en cada instante se sabe la pendiente", size=28, color=MUTED).move_to([3.8, 1.35, 0])
        self.play(m.LaggedStart(*[m.FadeIn(tick) for tick in ticks], lag_ratio=0.004), m.FadeIn(hint), run_time=1.6)
        self.wait(0.5)
        first = road(0, BLUE, 6).set_z_index(3)
        one = tex(r"s(t) = 2t - \frac{t^2}{2}", size=46, color=BLUE).move_to([3.8, 0.35, 0])
        self.play(m.Create(first), m.FadeIn(one), run_time=1.5)
        self.wait(0.4)
        start = m.ValueTracker(0)
        moving = m.always_redraw(lambda: road(start.get_value(), BLUE, 6).set_z_index(3))
        family = tex(r"s(t) = 2t - \frac{t^2}{2} + C", size=46, color=BLUE).move_to([3.8, 0.35, 0])
        self.remove(first)
        self.add(moving)
        self.play(m.FadeOut(one, run_time=0.3), m.FadeIn(family), start.animate.set_value(2), run_time=1.5)
        self.play(start.animate.set_value(-2), run_time=2.2)
        others = m.VGroup(*[road(c, MUTED, 3) for c in (-2, -1, 0, 1, 2)]).set_z_index(1)
        also = words("todas cumplen $s'(t) = v(t)$", size=30, color=MUTED).move_to([3.8, -0.5, 0])
        self.play(m.FadeIn(others), m.FadeIn(also))
        self.wait(0.7)
        dot = m.Dot(at(0, 1), radius=0.12, color=GREEN).set_z_index(6)
        datum = tex("s(0) = 1", size=46, color=GREEN).move_to([3.8, -1.35, 0])
        self.play(m.FadeIn(dot), m.FadeIn(datum))
        self.play(start.animate.set_value(1), run_time=1.5)
        chosen = tex(r"s(t) = 2t - \frac{t^2}{2} + 1", size=46, color=GREEN).move_to([3.8, -2.4, 0])
        self.play(m.FadeIn(chosen))
        self.wait(1)
        end = words("La velocidad da la forma; un dato inicial fija la altura", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
