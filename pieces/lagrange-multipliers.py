import math
import manimgx as m
from style import Piece, Plane, tex, words, MUTED, DIM, DEEP, BLUE, TEAL, AMBER, GREEN


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-3.5, -0.4), unit=1.05)
        title = words("El valor más alto sin salirse de la curva", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(
            m.Line(plane.at(-3.1, 0), plane.at(3.1, 0), color=DIM, stroke_width=2),
            m.Line(plane.at(0, -2.6), plane.at(0, 2.6), color=DIM, stroke_width=2),
        )

        def place(t):
            return 2 * math.sqrt(2) * math.cos(t), math.sqrt(2) * math.sin(t)

        road = m.VMobject(color=TEAL, stroke_width=5).set_points_as_corners(
            [plane.at(*place(2 * math.pi * k / 90)) for k in range(91)])

        def level(c, color, width):
            low = c / 3.1
            xs = [low * (3.1 / low) ** (k / 50) for k in range(51)]
            xs = [x for x in xs if c / x <= 2.6]
            return m.VMobject(color=color, stroke_width=width).set_points_as_corners([plane.at(x, c / x) for x in xs])

        goal = tex("f(x, y) = xy", size=42, color=BLUE).move_to([3.8, 2.1, 0])
        limit = tex("x^2 + 4y^2 = 8", size=42, color=TEAL).move_to([3.8, 1.35, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes))
        self.play(m.Create(road), m.FadeIn(limit), run_time=1.4)
        map_lines = m.VGroup(*[level(c, DEEP, 2) for c in (0.5, 1, 1.5, 2, 2.5, 3)])
        self.play(m.FadeIn(map_lines), m.FadeIn(goal))

        t = m.ValueTracker(0.12)

        def value():
            x, y = place(t.get_value())
            return x * y

        def toward(v, length, color, width):
            x, y = place(t.get_value())
            size = math.hypot(*v)
            return plane.arrow(x + length * v[0] / size, y + length * v[1] / size, color, start=(x, y), width=width)

        def rise():
            x, y = place(t.get_value())
            return toward((y, x), 1.05, BLUE, 7).set_z_index(4)

        def out():
            x, y = place(t.get_value())
            return toward((2 * x, 8 * y), 1.6, TEAL, 5).set_z_index(3)

        current = m.always_redraw(lambda: level(value(), AMBER, 4))
        spot = m.always_redraw(lambda: m.Dot(plane.at(*place(t.get_value())), radius=0.1, color=AMBER).set_z_index(5))
        rule = words("valor de $f$ en el punto", size=30, color=MUTED).move_to([3.8, 0.5, 0])
        number = m.always_redraw(lambda: m.DecimalNumber(value(), num_decimal_places=2, font_size=64, color=AMBER).move_to([3.8, -0.25, 0]))
        self.play(m.FadeIn(current), m.FadeIn(spot), m.FadeIn(rule), m.FadeIn(number))
        self.play(t.animate.set_value(1.3), run_time=3)
        self.play(t.animate.set_value(0.45), run_time=2)
        arrow_f, arrow_g = m.always_redraw(rise), m.always_redraw(out)
        names = m.VGroup(tex(r"\nabla f", size=40, color=BLUE), words("y", size=30, color=MUTED), tex(r"\nabla g", size=40, color=TEAL),
                         words("todavía apuntan distinto", size=30, color=MUTED)).arrange(m.RIGHT, buff=0.15).move_to([3.8, -1.1, 0])
        self.play(m.FadeIn(arrow_f), m.FadeIn(arrow_g), m.FadeIn(names))
        self.wait(1)
        self.play(t.animate.set_value(math.pi / 4), run_time=2.2)
        touch = words("en $(2, 1)$ las dos curvas apenas se tocan", size=30, color=GREEN).move_to([3.8, -1.1, 0])
        self.play(m.FadeOut(names), m.FadeIn(touch))
        numbers = tex(r"(1, 2) = \tfrac{1}{4}\,(4, 8)", size=42).move_to([3.8, -1.95, 0])
        law = tex(r"\nabla f = \lambda\, \nabla g", size=50, color=GREEN).move_to([3.8, -2.85, 0])
        self.play(m.FadeIn(numbers))
        self.play(m.FadeIn(law))
        self.wait(1)
        end = words("En el extremo, los dos gradientes van por la misma recta", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
