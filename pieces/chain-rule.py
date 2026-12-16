import math
import manimgx as m
from style import Piece, Plane, blend, tex, words, MUTED, DIM, DEEP, TEAL, GREEN, AMBER, BLUE, RED


def c(t):
    return 2 * math.cos(t), math.sin(t)


def height(t):
    return 2 * math.sin(t) ** 2


def rate(t):
    return 2 * math.sin(2 * t)


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-3.5, -0.6), unit=1.3)
        chart = Plane(center=(1.6, -3.0), unit=0.95)
        title = words("Caminar por una montaña y medir cómo cambia la altura", size=36, color=MUTED).to_edge(m.UP, buff=0.5)

        def ring(k):
            a, b = math.sqrt(4 - k), math.sqrt((4 - k) / 2)
            return m.VMobject(color=blend((DEEP, TEAL, GREEN), k / 4), stroke_width=2.5).set_points_as_corners(
                [plane.at(a * math.cos(2 * math.pi * j / 80), b * math.sin(2 * math.pi * j / 80)) for j in range(81)])

        rings = m.VGroup(*[ring(k) for k in (0, 1, 2, 3)])
        given = tex("f(x, y) = 4 - x^2 - 2y^2", size=38).move_to([3.8, 2.3, 0])
        way = tex("c(t) = (2\\cos t,\\, \\sin t)", size=38, color=AMBER).move_to([3.8, 1.65, 0])
        now = m.ValueTracker(0.001)
        trail = m.always_redraw(lambda: m.VMobject(color=AMBER, stroke_width=5).set_points_as_corners(
            [plane.at(*c(now.get_value() * k / 60)) for k in range(61)]))
        spot = m.always_redraw(lambda: m.Dot(plane.at(*c(now.get_value())), radius=0.1, color=AMBER).set_z_index(5))
        self.play(m.FadeIn(title), m.FadeIn(rings), m.FadeIn(given))
        self.play(m.FadeIn(way), m.FadeIn(trail), m.FadeIn(spot))

        axes = m.VGroup(
            m.Line(chart.at(0, 0), chart.at(4.6, 0), color=DIM, stroke_width=2),
            m.Line(chart.at(0, 0), chart.at(0, 2.4), color=DIM, stroke_width=2),
        )
        stretch = 4.2 / math.pi
        clock = tex("t", size=30, color=MUTED).next_to(chart.at(4.6, 0), m.RIGHT, buff=0.12)
        altitude = tex("f(c(t))", size=32, color=BLUE).next_to(chart.at(0, 2.4), m.RIGHT, buff=0.15)
        record = m.always_redraw(lambda: m.VMobject(color=BLUE, stroke_width=5).set_points_as_corners(
            [chart.at(stretch * now.get_value() * k / 60, height(now.get_value() * k / 60)) for k in range(61)]))
        mark = m.always_redraw(lambda: m.Dot(chart.at(stretch * now.get_value(), height(now.get_value())), radius=0.09, color=BLUE).set_z_index(5))
        self.play(m.FadeIn(axes), m.FadeIn(clock), m.FadeIn(altitude), m.FadeIn(record), m.FadeIn(mark))
        self.play(now.animate.set_value(math.pi / 4), run_time=2.4)

        def slope():
            t = now.get_value()
            x, y, lean = stretch * t, height(t), rate(t) / stretch
            reach = 0.75 / math.hypot(1, lean)
            return m.Line(chart.at(x - reach, y - reach * lean), chart.at(x + reach, y + reach * lean), color=RED, stroke_width=4)

        def climb():
            x, y = c(now.get_value())
            return plane.arrow(x - 0.5 * x, y - y, GREEN, start=(x, y)).set_z_index(4)

        def move():
            t = now.get_value()
            x, y = c(t)
            return plane.arrow(x - 1.2 * math.sin(t), y + 0.6 * math.cos(t), AMBER, start=(x, y)).set_z_index(4)

        touch, up, ahead = m.always_redraw(slope), m.always_redraw(climb), m.always_redraw(move)
        law = tex(r"\frac{d}{dt} f(c(t))", "=", r"\nabla f", r"\cdot", "c'(t)", size=42).move_to([3.8, 0.75, 0])
        for k, color in ((0, RED), (2, GREEN), (4, AMBER)):
            law[k].set_color(color)
        self.play(m.FadeIn(up), m.FadeIn(law[2]))
        self.play(m.FadeIn(ahead), m.FadeIn(law[3]), m.FadeIn(law[4]))
        self.play(m.FadeIn(touch), m.FadeIn(law[0]), m.FadeIn(law[1]))
        self.wait(1.2)
        note = words("ángulo agudo: sube", size=28, color=MUTED).move_to([-3.5, -3.2, 0])
        self.play(m.FadeIn(note), run_time=0.6)
        self.play(now.animate.set_value(math.pi / 2), run_time=2)
        flat = words("ángulo recto: ni sube ni baja", size=28, color=MUTED).move_to([-3.5, -3.2, 0])
        self.play(m.FadeOut(note), m.FadeIn(flat), run_time=0.6)
        self.wait(1)
        down = words("ángulo obtuso: baja", size=28, color=MUTED).move_to([-3.5, -3.2, 0])
        self.play(now.animate.set_value(3 * math.pi / 4), m.FadeOut(flat), run_time=2)
        self.play(m.FadeIn(down), run_time=0.6)
        self.wait(0.6)
        end = words("La derivada de la composición multiplica las dos derivadas", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
