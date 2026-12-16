import math
import manimgx as m
from style import Piece, Plane, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-3.5, -2.0), unit=0.95)
        at = plane.at
        title = words("Mover, estirar y encadenar", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(at(-3.2, 0), at(3.2, 0), color=MUTED, stroke_width=2), m.Line(at(0, -1), at(0, 4.6), color=MUTED, stroke_width=2))
        for value in (-2, -1, 1, 2):
            axes.add(m.Line(at(value, -0.07), at(value, 0.07), color=MUTED, stroke_width=2), tex(str(value), size=26, color=MUTED).move_to(at(value, -0.32)))

        def road(f, color, width=6):
            marks = [-3.1 + 6.2 * k / 240 for k in range(241)]
            return m.VMobject(color=color, stroke_width=width).set_points_as_corners([at(x, f(x)) for x in marks if -1 <= f(x) <= 4.5])

        base = road(lambda x: x * x, DIM, 5)
        across, raised, steep = m.ValueTracker(0), m.ValueTracker(0), m.ValueTracker(1)
        live = m.always_redraw(lambda: road(lambda x: steep.get_value() * (x - across.get_value()) ** 2 + raised.get_value(), BLUE).set_z_index(3))
        rule = tex("f(x) = x^2", size=46, color=BLUE).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(rule), m.FadeIn(live))
        self.add(base)
        cases = ((across, 1, 0, "f(x - 1)", "se corre a la derecha", 1.2), (raised, 1, 0, "f(x) + 1", "sube", 0.5), (steep, 3, 1, r"3\,f(x)", "se estira hacia arriba", -0.2))
        for tracker, goal, rest, formula, effect, level in cases:
            line = m.VGroup(tex(formula, size=42).move_to([2.2, level, 0]), words(effect, size=28, color=MUTED).move_to([4.95, level, 0]))
            self.play(m.FadeIn(line), run_time=0.4)
            self.play(tracker.animate.set_value(goal), run_time=1.1)
            self.wait(0.3)
            self.play(tracker.animate.set_value(rest), run_time=0.7)
        split = m.Line([1.0, -0.75, 0], [6.6, -0.75, 0], color=DIM, stroke_width=2)
        chain = tex(r"g(x) = x + 1", size=40, color=MUTED).move_to([3.8, -1.15, 0])
        self.play(m.FadeOut(live), m.FadeIn(split), m.FadeIn(chain))
        one = m.VGroup(tex(r"x \to x + 1 \to (x + 1)^2", size=40, color=GREEN).move_to([3.8, -1.85, 0]))
        two = m.VGroup(tex(r"x \to x^2 \to x^2 + 1", size=40, color=AMBER).move_to([3.8, -2.5, 0]))
        first = road(lambda x: (x + 1) ** 2, GREEN).set_z_index(3)
        second = road(lambda x: x * x + 1, AMBER).set_z_index(3)
        self.play(m.FadeIn(one), m.Create(first), run_time=1.3)
        self.play(m.FadeIn(two), m.Create(second), run_time=1.3)
        marks = m.VGroup(m.Dot(at(1, 4), radius=0.11, color=GREEN), m.Dot(at(1, 2), radius=0.11, color=AMBER)).set_z_index(6)
        stem = m.DashedLine(at(1, 0), at(1, 4), color=INK, stroke_width=2)
        tags = m.VGroup(tex("4", size=36, color=GREEN).move_to(at(1.35, 4)), tex("2", size=36, color=AMBER).move_to(at(0.76, 2.1)))
        same = tex(r"f(g(1)) = 4, \quad g(f(1)) = 2", size=40).move_to([3.8, -3.2, 0])
        self.play(m.FadeIn(stem), m.FadeIn(marks), m.FadeIn(tags), m.FadeIn(same))
        self.wait(1.4)
        end = words("Al componer, el orden cambia el resultado", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
