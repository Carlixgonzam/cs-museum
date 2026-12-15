import math
import manimgx as m
from style import Piece, Plane, tex, words, MUTED, DIM, BLUE, TEAL, AMBER

MATRIX = ((2, 1), (1, 2))


def image(x, y):
    return 2 * x + y, x + 2 * y


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-3.2, -0.3), unit=0.95)
        title = words("Casi todos los vectores cambian de dirección", size=36, color=MUTED).to_edge(m.UP, buff=0.4)
        matrix = tex(r"A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}", size=44).move_to([4, 1.9, 0])
        self.play(m.FadeIn(title), m.FadeIn(matrix))
        angles = [k * 15 for k in range(24) if k * 15 % 180 not in (45, 135)]
        before, after = m.VGroup(), m.VGroup()
        for degrees in angles:
            x, y = math.cos(math.radians(degrees)), math.sin(math.radians(degrees))
            before.add(plane.arrow(x, y, BLUE, width=3))
            after.add(plane.arrow(*image(x, y), BLUE, width=3))
        half = math.sqrt(0.5)
        stretched = [plane.arrow(s * half, s * half, AMBER) for s in (1, -1)]
        kept = [plane.arrow(s * half, -s * half, TEAL) for s in (1, -1)]
        special = m.VGroup(*stretched, *kept).set_z_index(3)
        self.play(m.LaggedStart(*[m.GrowArrow(a) for a in before], lag_ratio=0.04), run_time=1.6)
        self.play(*[m.GrowArrow(a) for a in special])
        lines = m.VGroup(
            m.DashedLine(plane.at(-2.6, -2.6), plane.at(2.6, 2.6), color=AMBER, stroke_width=2),
            m.DashedLine(plane.at(-2.6, 2.6), plane.at(2.6, -2.6), color=TEAL, stroke_width=2),
        )
        self.play(m.Create(lines))
        self.wait(0.8)

        longer = [plane.arrow(s * 3 * half, s * 3 * half, AMBER).set_z_index(3) for s in (1, -1)]
        self.play(
            *[m.Transform(a, b) for a, b in zip(before, after)],
            *[m.Transform(a, b) for a, b in zip(stretched, longer)],
            run_time=3,
        )
        self.wait(1)
        end = words("Estos dos no se salen de su recta", size=36).to_edge(m.UP, buff=0.4)
        self.play(m.FadeOut(title), m.FadeIn(end), before.animate.set_opacity(0.25))
        first = tex(r"A \begin{pmatrix} 1 \\ 1 \end{pmatrix} = 3 \begin{pmatrix} 1 \\ 1 \end{pmatrix}", size=40, color=AMBER).move_to([4, 0.4, 0])
        second = tex(r"A \begin{pmatrix} 1 \\ -1 \end{pmatrix} = 1 \begin{pmatrix} 1 \\ -1 \end{pmatrix}", size=40, color=TEAL).move_to([4, -1.0, 0])
        self.play(m.FadeIn(first))
        self.wait(0.8)
        self.play(m.FadeIn(second))
        self.wait(1.4)
        law = tex(r"A v = \lambda v", size=50).move_to([4, -2.3, 0])
        values = words("valores propios: 3 y 1", size=30, color=MUTED).next_to(law, m.DOWN, buff=0.25)
        self.play(m.FadeIn(law), m.FadeIn(values))
        self.wait(3)
