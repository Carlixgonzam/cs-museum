import math
import manimgx as m
from style import Piece, Plane, tex, words, MUTED, DIM, BLUE, TEAL, AMBER

HALF = math.sqrt(0.5)
WIDE = math.sqrt(3)


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-3.4, -0.3), unit=1.35)
        title = words("¿Qué curva es esta?", size=36, color=MUTED).to_edge(m.UP, buff=0.45)
        question = tex("x^2 - xy + y^2 = \\tfrac{3}{2}", size=46).move_to([3.7, 2.0, 0])
        axes = m.VGroup(
            m.Line(plane.at(-2.3, 0), plane.at(2.3, 0), color=MUTED, stroke_width=2),
            m.Line(plane.at(0, -2.1), plane.at(0, 2.1), color=MUTED, stroke_width=2),
        )

        def spot(t):
            p, q = WIDE * math.cos(t), math.sin(t)
            return plane.at(HALF * (p - q), HALF * (p + q))

        curve = m.ParametricFunction(spot, t_range=[0, 2 * math.pi, 0.02], color=AMBER, stroke_width=5)
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(question))
        self.play(m.Create(curve), run_time=2)
        blame = words("el término $xy$ la tiene inclinada", size=30, color=MUTED).next_to(question, m.DOWN, buff=0.3)
        self.play(m.FadeIn(blame))
        self.wait(1.2)

        matrix = tex(r"A = \begin{pmatrix} 1 & -\frac{1}{2} \\ -\frac{1}{2} & 1 \end{pmatrix}", size=40).move_to([3.7, 0.2, 0])
        self.play(m.FadeIn(matrix))
        long = plane.arrow(WIDE * HALF, WIDE * HALF, BLUE).set_z_index(3)
        short = plane.arrow(-HALF, HALF, TEAL).set_z_index(3)
        first = tex(r"\lambda_1 = \tfrac{1}{2}", size=40, color=BLUE)
        second = tex(r"\lambda_2 = \tfrac{3}{2}", size=40, color=TEAL)
        m.VGroup(first, second).arrange(m.RIGHT, buff=0.9).move_to([3.7, -1.1, 0])
        self.play(m.GrowArrow(long), m.FadeIn(first))
        self.play(m.GrowArrow(short), m.FadeIn(second))
        self.wait(1.4)

        center = plane.at(0, 0)
        turning = m.VGroup(curve, long, short)
        self.play(m.Rotate(turning, angle=-m.PI / 4, about_point=center), run_time=2.4)
        clean = tex(r"\tfrac{1}{2}\,u^2 + \tfrac{3}{2}\,v^2 = \tfrac{3}{2}", size=44, color=AMBER).move_to([3.7, -2.2, 0])
        names = m.VGroup(
            tex("u", size=36, color=MUTED).next_to(plane.at(2.3, 0), m.DOWN, buff=0.15),
            tex("v", size=36, color=MUTED).next_to(plane.at(0, 2.1), m.RIGHT, buff=0.15),
        )
        self.play(m.FadeIn(clean), m.FadeIn(names))
        self.wait(1.4)
        end = words("Los vectores propios son los ejes de la elipse", size=36).to_edge(m.UP, buff=0.45)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
