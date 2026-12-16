import manimgx as m
from style import Piece, Plane, matrix, tex, words, MUTED, DIM, BLUE, TEAL, AMBER

MOVE = ((2, -1), (1, 1))


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-3.4, -0.5), unit=0.6)
        title = words("Basta saber a dónde van dos vectores", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        grid = plane.grid(2, color=DIM)
        e1 = plane.arrow(1, 0, BLUE).set_z_index(3)
        e2 = plane.arrow(0, 1, TEAL).set_z_index(3)
        self.play(m.FadeIn(title), m.Create(grid))
        self.play(m.GrowArrow(e1), m.GrowArrow(e2))
        names = m.VGroup(tex("e_1", size=42, color=BLUE), tex("e_2", size=42, color=TEAL)).arrange(m.RIGHT, buff=0.7).move_to([3.7, 2.1, 0])
        self.play(m.FadeIn(names))

        v = plane.arrow(1, 2, AMBER).set_z_index(4)
        known = tex("v = 1\\,e_1 + 2\\,e_2", size=42, color=AMBER).move_to([3.7, 1.3, 0])
        self.play(m.GrowArrow(v), m.FadeIn(known))
        self.wait(1.2)

        self.play(
            m.Transform(grid, plane.grid(2, matrix=MOVE, color=DIM)),
            m.Transform(e1, plane.arrow(2, 1, BLUE).set_z_index(3)),
            m.Transform(e2, plane.arrow(-1, 1, TEAL).set_z_index(3)),
            m.Transform(v, plane.arrow(0, 3, AMBER).set_z_index(4)),
            run_time=2.6,
        )
        first = tex("T(e_1) = (2, 1)", size=38, color=BLUE).move_to([2.1, 2.1, 0])
        second = tex("T(e_2) = (-1, 1)", size=38, color=TEAL).move_to([5.2, 2.1, 0])
        self.play(m.FadeOut(names), m.FadeIn(first), m.FadeIn(second))
        self.wait(1)

        walk = m.VGroup(
            plane.arrow(1, 2, TEAL, start=(2, 1), width=5),
            plane.arrow(0, 3, TEAL, start=(1, 2), width=5),
        ).set_z_index(3)
        carried = tex("T(v) = 1\\,T(e_1) + 2\\,T(e_2)", size=42, color=AMBER).move_to([3.7, 0.5, 0])
        self.play(m.FadeIn(carried))
        self.play(m.LaggedStart(*[m.GrowArrow(a) for a in walk], lag_ratio=0.5), run_time=1.5)
        self.wait(1)

        table = matrix([[2, -1], [1, 1]], colors=[BLUE, TEAL], size=50)
        times = matrix([[1], [2]], colors=[AMBER], size=50)
        equals = tex("=", size=50)
        answer = matrix([[0], [3]], colors=[AMBER], size=50)
        m.VGroup(table, times, equals, answer).arrange(m.RIGHT, buff=0.22).move_to([3.7, -1.1, 0])
        self.play(m.FadeIn(table[1]))
        self.play(m.Indicate(first, color=BLUE), m.FadeIn(table[0][0], table[0][2]))
        self.play(m.Indicate(second, color=TEAL), m.FadeIn(table[0][1], table[0][3]))
        columns = words("las columnas son $T(e_1)$ y $T(e_2)$", size=30, color=MUTED).move_to([3.7, -2.2, 0])
        self.play(m.FadeIn(columns))
        self.play(m.FadeIn(times), m.FadeIn(equals), m.FadeIn(answer))
        self.wait(1.4)
        end = words("Toda función lineal del plano es multiplicar por una matriz", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
