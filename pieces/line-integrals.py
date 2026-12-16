import math
import manimgx as m
from style import Piece, Plane, tex, words, MUTED, BLUE, AMBER, GREEN, RED, INK


def force(x, y):
    return -y, x


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-3.5, -0.4), unit=1.1)
        title = words("Empujar un punto de un lugar a otro", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        arrows = plane.field(force, 2.5, 2.5, step=0.5, stretch=0.4, colors=("#1b3346", "#1c5a55", "#2f7a62"))
        rule = tex("F(x, y) = (-y,\\, x)", size=44).move_to([3.8, 2.1, 0])
        ends = m.VGroup(m.Dot(plane.at(2, 0), radius=0.1, color=INK), m.Dot(plane.at(0, 2), radius=0.1, color=INK),
                        tex("A", size=36).next_to(plane.at(2, 0), m.DOWN, buff=0.18), tex("B", size=36).next_to(plane.at(0, 2), m.LEFT, buff=0.18)).set_z_index(5)
        self.play(m.FadeIn(title), m.FadeIn(arrows), m.FadeIn(rule))
        self.play(m.FadeIn(ends))

        def trip(place, pace, work, long, color, name, height, total):
            now = m.ValueTracker(0.001)
            trail = m.always_redraw(lambda: m.VMobject(color=color, stroke_width=6).set_points_as_corners(
                [plane.at(*place(now.get_value() * k / 60)) for k in range(61)]).set_z_index(3))

            def push():
                x, y = place(now.get_value())
                u, v = force(x, y)
                return plane.arrow(x + 0.55 * u, y + 0.55 * v, RED, start=(x, y), width=5).set_z_index(4)

            def useful():
                x, y = place(now.get_value())
                u, v = force(x, y)
                a, b = pace(now.get_value())
                part = (u * a + v * b) / (a * a + b * b)
                return plane.arrow(x + 0.55 * part * a, y + 0.55 * part * b, GREEN, start=(x, y), width=8).set_z_index(5)

            full, good = m.always_redraw(push), m.always_redraw(useful)
            label = words(name, size=32, color=color).move_to([3.8, height, 0])
            number = m.always_redraw(lambda: m.DecimalNumber(work(now.get_value()), num_decimal_places=2, font_size=54, color=color)
                                     .move_to([3.8, height - 0.65, 0]))
            self.play(m.FadeIn(trail), m.FadeIn(full), m.FadeIn(good), m.FadeIn(label), m.FadeIn(number), run_time=0.8)
            return now, long, full, good, total, height, color

        arc = trip(lambda t: (2 * math.cos(t), 2 * math.sin(t)), lambda t: (-math.sin(t), math.cos(t)), lambda t: 4 * t, math.pi / 2,
                   AMBER, "por el arco", 1.2, "2\\pi")
        helps = m.VGroup(words("la fuerza", size=28, color=RED), words("y la parte que empuja hacia adelante", size=28, color=GREEN)
                         ).arrange(m.RIGHT, buff=0.15).move_to([3.8, -2.2, 0])
        self.play(m.FadeIn(helps))
        self.play(arc[0].animate.set_value(arc[1]), run_time=4, rate_func=m.linear)
        self.wait(0.5)
        self.play(m.FadeOut(arc[2]), m.FadeOut(arc[3]), run_time=0.5)
        line = trip(lambda t: (2 - 2 * t, 2 * t), lambda t: (-1, 1), lambda t: 4 * t, 1, BLUE, "por la recta", -0.4, "4")
        self.play(line[0].animate.set_value(line[1]), run_time=4, rate_func=m.linear)
        self.wait(0.5)
        self.play(m.FadeOut(line[2]), m.FadeOut(line[3]), m.FadeOut(helps), run_time=0.5)
        law = tex(r"\int_c F \cdot ds = \int_a^b F(c(t)) \cdot c'(t)\, dt", size=42, color=GREEN).move_to([3.8, -2.3, 0])
        self.play(m.FadeIn(law))
        end = words("Mismo comienzo y mismo final, pero distinto trabajo", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
