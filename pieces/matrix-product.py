import manimgx as m
from style import Piece, Plane, tex, words, MUTED, BLUE, TEAL, AMBER

START = ((1, 0), (0, 1))
TURN = ((0, -1), (1, 0))
BOTH = ((1, -1), (1, 0))


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-2.9, -0.4), unit=0.88)
        title = words("Una matriz mueve todo el plano", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        fixed = plane.grid(3, color="#1d2126")
        grid = plane.grid(2, color=BLUE)
        e1 = plane.arrow(1, 0, AMBER).set_z_index(3)
        e2 = plane.arrow(0, 1, TEAL).set_z_index(3)
        self.play(m.FadeIn(title), m.FadeIn(fixed), m.Create(grid))
        self.play(m.GrowArrow(e1), m.GrowArrow(e2))
        names = m.VGroup(tex("e_1", size=40, color=AMBER), tex("e_2", size=40, color=TEAL)).arrange(m.RIGHT, buff=0.6).move_to([3.6, 1.9, 0])
        self.play(m.FadeIn(names))
        self.wait(0.8)

        turn = tex(r"B = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}", size=42).move_to([3.6, 1.7, 0])
        turn_note = words("girar 90 grados", size=30, color=MUTED).next_to(turn, m.DOWN, buff=0.2)
        self.play(m.FadeOut(names), m.FadeIn(turn), m.FadeIn(turn_note))
        self.play(
            m.Rotate(grid, angle=m.PI / 2, about_point=plane.at(0, 0)),
            m.Rotate(e1, angle=m.PI / 2, about_point=plane.at(0, 0)),
            m.Rotate(e2, angle=m.PI / 2, about_point=plane.at(0, 0)),
            run_time=2.2,
        )
        self.wait(1)

        lean = tex(r"A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}", size=42).move_to([3.6, -0.1, 0])
        lean_note = words("inclinar hacia la derecha", size=30, color=MUTED).next_to(lean, m.DOWN, buff=0.2)
        self.play(m.FadeIn(lean), m.FadeIn(lean_note))
        turned = plane.grid(2, matrix=TURN, color=BLUE)
        self.remove(grid)
        self.add(turned)
        self.play(
            m.Transform(turned, plane.grid(2, matrix=BOTH, color=BLUE)),
            m.Transform(e1, plane.arrow(1, 1, AMBER).set_z_index(3)),
            m.Transform(e2, plane.arrow(-1, 0, TEAL).set_z_index(3)),
            run_time=2.2,
        )
        self.wait(1)

        product = tex(r"AB = \begin{pmatrix} 1 & -1 \\ 1 & 0 \end{pmatrix}", size=46).move_to([3.6, -2.1, 0])
        self.play(m.FadeIn(product))
        first = tex("e_1 \\mapsto (1, 1)", size=34, color=AMBER).next_to(plane.at(1, 1), m.UR, buff=0.12).set_z_index(4)
        other = tex("e_2 \\mapsto (-1, 0)", size=34, color=TEAL).next_to(plane.at(-1, 0), m.DOWN, buff=0.2).set_z_index(4)
        for label in (first, other):
            label.add_background_rectangle(color="#000000", opacity=0.85, buff=0.06)
        self.play(m.FadeIn(first), m.FadeIn(other))
        self.wait(1.8)
        end = words("$AB$ es hacer primero $B$ y después $A$", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(1.5)
        columns = words("sus columnas dicen a dónde van $e_1$ y $e_2$", size=30, color=MUTED).next_to(product, m.DOWN, buff=0.25)
        self.play(m.FadeIn(columns))
        self.wait(3)
