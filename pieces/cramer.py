import manimgx as m
from style import Piece, Plane, tex, words, MUTED, DIM, BLUE, TEAL, AMBER, GREEN

A1 = (2, 1)
A2 = (1, 2)
B = (5, 4)


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-6.1, -2.7), unit=0.76)
        title = words("Resolver un sistema comparando áreas", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(
            m.Line(plane.at(-0.6, 0), plane.at(6.6, 0), color=DIM, stroke_width=2),
            m.Line(plane.at(0, -0.6), plane.at(0, 6.6), color=DIM, stroke_width=2),
        )

        def sheet(p, q, color, opacity=0.4):
            corners = [(0, 0), p, (p[0] + q[0], p[1] + q[1]), q]
            return m.Polygon(*[plane.at(*c) for c in corners], color=color, fill_color=color, fill_opacity=opacity, stroke_width=2)

        system = tex("x", "\\,(2, 1)", "+", "y", "\\,(1, 2)", "=", "(5, 4)", size=44).move_to([3.6, 2.1, 0])
        system[1].set_color(BLUE)
        system[4].set_color(TEAL)
        system[6].set_color(AMBER)
        a1 = plane.arrow(*A1, BLUE).set_z_index(4)
        a2 = plane.arrow(*A2, TEAL).set_z_index(4)
        b = plane.arrow(*B, AMBER).set_z_index(4)
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(system))
        self.play(m.GrowArrow(a1), m.GrowArrow(a2))
        small = sheet(A1, A2, GREEN, 0.5).set_z_index(2)
        small_text = tex("\\det(a_1, a_2) = 3", size=40, color=GREEN).move_to([3.6, 1.3, 0])
        self.play(m.FadeIn(small), m.FadeIn(small_text))
        self.wait(1)
        self.play(m.GrowArrow(b))
        big = sheet(B, A2, AMBER, 0.3).set_z_index(1)
        big_text = tex("\\det(b, a_2) = 6", size=40, color=AMBER).move_to([3.6, 0.6, 0])
        self.play(m.FadeIn(big), m.FadeIn(big_text))
        self.wait(1.2)

        slide = words("al deslizarlo hacia abajo, el área no cambia", size=28, color=MUTED).move_to([3.6, -0.1, 0])
        self.play(m.FadeIn(slide))
        self.play(m.Transform(big, sheet((4, 2), A2, AMBER, 0.3).set_z_index(1)),
                  m.Transform(b, plane.arrow(4, 2, AMBER).set_z_index(3)), run_time=2.4)
        self.wait(0.6)
        copy = m.Polygon(*[plane.at(*c) for c in (A1, (4, 2), (5, 4), (3, 3))], color=GREEN, fill_color=GREEN, fill_opacity=0.5, stroke_width=2).set_z_index(2)
        twice = words("y cabe dos veces el primero", size=28, color=GREEN).next_to(slide, m.DOWN, buff=0.18)
        self.play(m.TransformFromCopy(small, copy), m.FadeIn(twice), run_time=1.4)
        self.wait(1.2)
        x = tex(r"x = \frac{\det(b, a_2)}{\det(a_1, a_2)} = \frac{6}{3} = 2", size=40).move_to([3.6, -1.6, 0])
        y = tex(r"y = \frac{\det(a_1, b)}{\det(a_1, a_2)} = \frac{3}{3} = 1", size=40).move_to([3.6, -2.85, 0])
        self.play(m.FadeIn(x))
        self.wait(0.8)
        self.play(m.FadeIn(y))
        end = words("Cada incógnita es un cociente de dos determinantes", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
