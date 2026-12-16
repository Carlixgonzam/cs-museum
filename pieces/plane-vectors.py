import manimgx as m
from style import Piece, Plane, tex, words, MUTED, DIM, BLUE, TEAL, AMBER, GREEN

U = (3, 1)
V = (1, 2)
SUM = (4, 3)


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-4.6, -1.4), unit=1.0)
        title = words("Sumar es caminar un vector y después el otro", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(
            m.Line(plane.at(-1.6, 0), plane.at(4.8, 0), color=DIM, stroke_width=2),
            m.Line(plane.at(0, -2.1), plane.at(0, 4), color=DIM, stroke_width=2),
        )
        u = plane.arrow(*U, BLUE)
        v = plane.arrow(*V, TEAL)
        u_name = tex("u", size=40, color=BLUE).next_to(plane.at(1.5, 0.5), m.DOWN, buff=0.2)
        v_name = tex("v", size=40, color=TEAL).next_to(plane.at(0.5, 1), m.LEFT, buff=0.2)
        given = tex(r"u = (3, 1) \qquad v = (1, 2)", size=40).move_to([3.7, 1.9, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes))
        self.play(m.GrowArrow(u), m.FadeIn(u_name))
        self.play(m.GrowArrow(v), m.FadeIn(v_name), m.FadeIn(given))
        self.wait(0.6)

        v_after = plane.arrow(*SUM, TEAL, start=U)
        u_after = plane.arrow(*SUM, BLUE, start=V)
        total = plane.arrow(*SUM, AMBER, width=8).set_z_index(3)
        added = tex("u + v = (4, 3)", size=44, color=AMBER).move_to([3.7, 0.9, 0])
        self.play(m.TransformFromCopy(v, v_after), run_time=1.2)
        self.play(m.GrowArrow(total), m.FadeIn(added))
        self.wait(0.8)
        self.play(m.TransformFromCopy(u, u_after), run_time=1.2)
        order = words("en el otro orden se llega al mismo punto", size=30, color=MUTED).move_to([3.7, 0.1, 0])
        self.play(m.FadeIn(order))
        self.wait(1.4)

        path = m.VGroup(u, v, u_after, v_after, u_name, v_name)
        base = m.Line(plane.at(0, 0), plane.at(4, 0), color=GREEN, stroke_width=5)
        rise = m.Line(plane.at(4, 0), plane.at(4, 3), color=GREEN, stroke_width=5)
        four = tex("4", size=38, color=GREEN).next_to(plane.at(2, 0), m.DOWN, buff=0.2)
        three = tex("3", size=38, color=GREEN).next_to(plane.at(4, 1.5), m.RIGHT, buff=0.2)
        norm = tex(r"\lVert u + v \rVert = \sqrt{4^2 + 3^2} = 5", size=44, color=GREEN).move_to([3.7, -0.9, 0])
        self.play(m.FadeOut(path), m.FadeOut(order))
        self.play(m.Create(base), m.Create(rise), m.FadeIn(four), m.FadeIn(three))
        self.play(m.FadeIn(norm))
        self.wait(1.8)

        self.play(m.FadeOut(m.VGroup(base, rise, four, three, total, added, norm)))
        factor = m.ValueTracker(1)
        line = m.DashedLine(plane.at(-1.05, -2.1), plane.at(2.05, 4.1), color=DIM, stroke_width=2)
        scaled = m.always_redraw(lambda: plane.arrow(factor.get_value(), 2 * factor.get_value() + 0.0001, TEAL, width=8))
        number = m.always_redraw(lambda: m.DecimalNumber(factor.get_value(), num_decimal_places=1, font_size=60, color=TEAL).next_to([3.9, 0.4, 0], m.LEFT, buff=0))
        tail = tex("v", size=60, color=TEAL).move_to([4.2, 0.32, 0])
        end = words("Multiplicar por un número estira, encoge o voltea", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end), m.FadeIn(line), m.FadeIn(scaled), m.FadeIn(number), m.FadeIn(tail))
        self.play(factor.animate.set_value(1.9), run_time=1.5)
        self.play(factor.animate.set_value(0.5), run_time=1.5)
        self.wait(0.4)
        self.play(factor.animate.set_value(0.2), run_time=0.5)
        self.play(factor.animate.set_value(-1), run_time=1.6)
        self.wait(2.6)
