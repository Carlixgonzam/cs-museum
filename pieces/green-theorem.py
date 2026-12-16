import math
import manimgx as m
from style import Piece, Plane, tex, words, MUTED, DIM, BLUE, TEAL, AMBER, GREEN

ACROSS, TALL = 4, 3


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-5.9, -2.6), unit=1.2)
        title = words("Muchos giros pequeños hacen uno grande", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        grid = m.VGroup(
            *[m.Line(plane.at(k, 0), plane.at(k, TALL), color=DIM, stroke_width=2) for k in range(ACROSS + 1)],
            *[m.Line(plane.at(0, k), plane.at(ACROSS, k), color=DIM, stroke_width=2) for k in range(TALL + 1)],
        )
        gap = 0.11
        inner, outer = m.VGroup(), m.VGroup()
        for i in range(ACROSS):
            for j in range(TALL):
                a, b = (i + gap, j + gap), (i + 1 - gap, j + gap)
                c, d = (i + 1 - gap, j + 1 - gap), (i + gap, j + 1 - gap)
                sides = [(a, b, j == 0), (b, c, i == ACROSS - 1), (c, d, j == TALL - 1), (d, a, i == 0)]
                for start, finish, on_edge in sides:
                    side = plane.arrow(*finish, AMBER if on_edge else BLUE, start=start, width=4)
                    (outer if on_edge else inner).add(side)
        self.play(m.FadeIn(title), m.FadeIn(grid))
        self.play(m.FadeIn(inner), m.FadeIn(outer.set_color(BLUE)))
        spin = words("cada cuadrito gira por su cuenta", size=32, color=BLUE).move_to([3.8, 1.9, 0])
        self.play(m.FadeIn(spin))
        self.wait(1.2)
        cancel = words("los vecinos van en sentidos contrarios", size=32, color=MUTED).move_to([3.8, 1.3, 0])
        self.play(m.FadeIn(cancel))
        self.play(inner.animate.set_opacity(0.12), outer.animate.set_color(AMBER), run_time=1.6)
        left = words("por dentro se cancelan: queda el borde", size=32, color=AMBER).move_to([3.8, 0.7, 0])
        self.play(m.FadeIn(left))
        self.wait(0.8)
        law = tex(r"\oint_{\partial D} P\, dx + Q\, dy = \iint_D \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right) dA", size=33)
        law.move_to([3.7, -0.8, 0])
        self.play(m.FadeIn(law))
        self.wait(2)

        second = words("Caminar por el borde para medir un área", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(m.VGroup(grid, inner, outer, spin, cancel, left)), m.FadeOut(title), m.FadeIn(second),
                  law.animate.move_to([3.7, 1.7, 0]))
        field = tex(r"P = -\tfrac{y}{2}, \quad Q = \tfrac{x}{2}, \quad Q_x - P_y = 1", size=38).move_to([3.7, 0.4, 0])
        lake = Plane(center=(-3.5, -0.4), unit=0.95)

        def shore(t):
            return lake.at(3 * math.cos(t), 2 * math.sin(t))

        edge = m.VMobject(color=TEAL, stroke_width=4).set_points_as_corners([shore(2 * math.pi * k / 90) for k in range(91)])
        far = m.ValueTracker(0.01)

        def swept():
            t = far.get_value()
            return m.Polygon(lake.at(0, 0), *[shore(t * k / 60) for k in range(61)], color=AMBER, fill_color=AMBER,
                             fill_opacity=0.3, stroke_width=1.5)

        fan = m.always_redraw(swept)
        walker = m.always_redraw(lambda: m.Dot(shore(far.get_value()), radius=0.11, color=AMBER).set_z_index(4))
        number = m.always_redraw(lambda: m.DecimalNumber(3 * far.get_value(), num_decimal_places=2, font_size=64, color=AMBER).move_to([3.7, -0.8, 0]))
        tally = words("integral recorrida hasta el punto", size=28, color=MUTED).move_to([3.7, -1.5, 0])
        self.play(m.FadeIn(edge), m.FadeIn(field))
        self.play(m.FadeIn(fan), m.FadeIn(walker), m.FadeIn(number), m.FadeIn(tally))
        self.play(far.animate.set_value(2 * math.pi), run_time=5, rate_func=m.linear)
        result = tex(r"\pi \cdot 3 \cdot 2 = 6\pi \approx 18.85", size=44, color=GREEN).move_to([3.7, -2.5, 0])
        self.play(m.FadeIn(result))
        end = words("Lo que pasa adentro se puede leer en el borde", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(second), m.FadeIn(end))
        self.wait(3)
