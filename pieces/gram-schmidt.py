import math
import manimgx as m
from style import Piece, Plane, tex, words, MUTED, DIM, BLUE, TEAL, AMBER, RED

V1 = (3, 1)
V2 = (1, 2)
SHADOW = (1.5, 0.5)
REST = (-0.5, 1.5)


def corner(plane, size=0.16):
    long = math.sqrt(10)
    a = (3 / long * size, 1 / long * size)
    b = (-1 / long * size, 3 / long * size)
    return m.VMobject(color=MUTED, stroke_width=2.5).set_points_as_corners(
        [plane.at(*a), plane.at(a[0] + b[0], a[1] + b[1]), plane.at(*b)]
    )


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-4.4, -2.1), unit=1.75)
        title = words("Enderezar una base, vector por vector", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        v1 = plane.arrow(*V1, BLUE).set_z_index(2)
        v2 = plane.arrow(*V2, TEAL).set_z_index(2)
        v1_name = tex("v_1", size=40, color=BLUE).next_to(plane.at(*V1), m.DOWN, buff=0.2)
        v2_name = tex("v_2", size=40, color=TEAL).next_to(plane.at(*V2), m.RIGHT, buff=0.2)
        given = tex("v_1 = (3, 1) \\quad v_2 = (1, 2)", size=36).move_to([4.2, 2.1, 0])
        self.play(m.FadeIn(title))
        self.play(m.GrowArrow(v1), m.GrowArrow(v2), m.FadeIn(v1_name), m.FadeIn(v2_name), m.FadeIn(given))
        self.wait(1)

        drop = m.DashedLine(plane.at(*V2), plane.at(*SHADOW), color=MUTED, stroke_width=3)
        shadow = plane.arrow(*SHADOW, RED, width=8).set_z_index(3)
        step = words("la sombra de $v_2$ sobre $v_1$", size=30, color=RED).move_to([4.2, 1.2, 0])
        projection = tex(r"\frac{v_2 \cdot v_1}{v_1 \cdot v_1}\, v_1 = \frac{5}{10}\, v_1", size=36, color=RED).next_to(step, m.DOWN, buff=0.25)
        self.play(m.Create(drop))
        self.play(m.GrowArrow(shadow), m.FadeIn(step))
        self.play(m.FadeIn(projection))
        self.wait(1.6)

        hanging = plane.arrow(*V2, AMBER, start=SHADOW).set_z_index(3)
        rest = plane.arrow(*REST, AMBER).set_z_index(3)
        less = words("se la quitamos", size=30, color=AMBER).next_to(projection, m.DOWN, buff=0.4)
        difference = tex(r"w_2 = (1, 2) - \tfrac{1}{2}(3, 1) = \left(-\tfrac{1}{2}, \tfrac{3}{2}\right)", size=34, color=AMBER).next_to(less, m.DOWN, buff=0.22)
        self.play(m.FadeOut(drop), m.GrowArrow(hanging), m.FadeIn(less))
        self.play(m.Transform(hanging, rest), m.FadeIn(difference), run_time=1.6)
        self.play(m.Create(corner(plane)), m.FadeOut(v2), m.FadeOut(v2_name), m.FadeOut(shadow))
        zero = tex(r"v_1 \cdot w_2 = -\tfrac{3}{2} + \tfrac{3}{2} = 0", size=34).next_to(difference, m.DOWN, buff=0.35)
        self.play(m.FadeIn(zero))
        self.wait(1.8)

        long = math.sqrt(10)
        circle = m.Circle(radius=plane.unit, color=DIM, stroke_width=2.5).move_to(plane.at(0, 0))
        one = plane.arrow(3 / long, 1 / long, BLUE).set_z_index(3)
        two = plane.arrow(-1 / long, 3 / long, AMBER).set_z_index(3)
        end = words("Al final se ajusta el largo a 1: base ortonormal", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.Create(circle), m.FadeOut(title), m.FadeIn(end), m.FadeOut(v1_name))
        self.play(m.Transform(v1, one), m.Transform(hanging, two), run_time=1.6)
        u1 = tex("u_1", size=40, color=BLUE).next_to(one.get_end(), m.RIGHT, buff=0.15)
        u2 = tex("u_2", size=40, color=AMBER).next_to(two.get_end(), m.UP, buff=0.15)
        self.play(m.FadeIn(u1), m.FadeIn(u2))
        self.wait(3)
