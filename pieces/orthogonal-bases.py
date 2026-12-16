import manimgx as m
from style import Piece, Plane, tex, words, MUTED, DIM, BLUE, TEAL, AMBER, GREEN

B1 = (0.8, 0.6)
B2 = (-0.6, 0.8)
V = (1, 2)


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-4.0, -2.1), unit=1.85)
        title = words("Hallar coordenadas sin resolver un sistema", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        rails = m.VGroup(
            m.Line(plane.at(-0.5 * B1[0], -0.5 * B1[1]), plane.at(2.6 * B1[0], 2.6 * B1[1]), color=DIM, stroke_width=2),
            m.Line(plane.at(-0.5 * B2[0], -0.5 * B2[1]), plane.at(1.7 * B2[0], 1.7 * B2[1]), color=DIM, stroke_width=2),
        )
        b1 = plane.arrow(*B1, BLUE, width=8).set_z_index(4)
        b2 = plane.arrow(*B2, TEAL, width=8).set_z_index(4)
        b1_name = tex("b_1", size=40, color=BLUE).next_to(plane.at(0.45, 0.28), m.DR, buff=0.12)
        b2_name = tex("b_2", size=40, color=TEAL).next_to(plane.at(-0.3, 0.4), m.DL, buff=0.1)
        self.play(m.FadeIn(title), m.FadeIn(rails))
        self.play(m.GrowArrow(b1), m.GrowArrow(b2), m.FadeIn(b1_name), m.FadeIn(b2_name))
        base = tex(r"b_1 = \left(\tfrac{4}{5}, \tfrac{3}{5}\right) \quad b_2 = \left(-\tfrac{3}{5}, \tfrac{4}{5}\right)", size=38).move_to([3.5, 2.1, 0])
        facts = words("largo 1 y perpendiculares", size=30, color=MUTED).next_to(base, m.DOWN, buff=0.22)
        self.play(m.FadeIn(base), m.FadeIn(facts))
        self.wait(0.8)

        v = plane.arrow(*V, AMBER).set_z_index(3)
        v_name = tex("v = (1, 2)", size=40, color=AMBER).next_to(plane.at(*V), m.UP, buff=0.15)
        self.play(m.GrowArrow(v), m.FadeIn(v_name))
        self.wait(0.6)

        on_first = (2 * B1[0], 2 * B1[1])
        drop_first = m.DashedLine(plane.at(*V), plane.at(*on_first), color=MUTED, stroke_width=3)
        shade_first = m.Line(plane.at(0, 0), plane.at(*on_first), color=BLUE, stroke_width=12).set_opacity(0.55).set_z_index(2)
        dot_first = tex(r"v \cdot b_1 = 1 \cdot \tfrac{4}{5} + 2 \cdot \tfrac{3}{5} = 2", size=42, color=BLUE).move_to([3.5, 0.5, 0])
        self.play(m.Create(drop_first))
        self.play(m.Create(shade_first), m.FadeIn(dot_first))
        self.wait(1.2)
        drop_second = m.DashedLine(plane.at(*V), plane.at(*B2), color=MUTED, stroke_width=3)
        shade_second = m.Line(plane.at(0, 0), plane.at(*B2), color=TEAL, stroke_width=12).set_opacity(0.55).set_z_index(2)
        dot_second = tex(r"v \cdot b_2 = -1 \cdot \tfrac{3}{5} + 2 \cdot \tfrac{4}{5} = 1", size=42, color=TEAL).move_to([3.5, -0.4, 0])
        self.play(m.Create(drop_second))
        self.play(m.Create(shade_second), m.FadeIn(dot_second))
        self.wait(1.2)
        answer = tex("v =", "2\\,b_1", "+", "1\\,b_2", size=52).move_to([3.5, -1.5, 0])
        answer[1].set_color(BLUE)
        answer[3].set_color(TEAL)
        self.play(m.FadeIn(answer))
        self.wait(1)
        check = tex(r"\lVert v \rVert^2 = 2^2 + 1^2 = 5", size=40, color=GREEN).move_to([3.5, -2.4, 0])
        self.play(m.FadeIn(check))
        end = words("En una base ortonormal, cada coordenada es una sombra", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
