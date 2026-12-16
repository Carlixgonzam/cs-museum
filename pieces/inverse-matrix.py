import manimgx as m
from style import Piece, Plane, tex, words, MUTED, BLUE, AMBER, RED, GREEN

SAME = ((1, 0), (0, 1))
LEAN = ((2, 1), (1, 1))
FLAT = ((2, 1), (1, 0.5))
LETTER = [(0, 0), (0, 1.7), (1.1, 1.7), (1.1, 1.35), (0.38, 1.35), (0.38, 1), (0.85, 1), (0.85, 0.65), (0.38, 0.65), (0.38, 0)]


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-3.4, -0.4), unit=0.58)
        title = words("¿Se puede deshacer lo que hizo una matriz?", size=36, color=MUTED).to_edge(m.UP, buff=0.5)

        def letter(matrix, color=AMBER):
            (a, b), (c, d) = matrix
            corners = [plane.at(a * x + b * y, c * x + d * y) for x, y in LETTER]
            return m.Polygon(*corners, color=color, fill_color=color, fill_opacity=0.9, stroke_width=2).set_z_index(3)

        grid = plane.grid(2, color=BLUE)
        shape = letter(SAME)
        self.play(m.FadeIn(title), m.Create(grid))
        self.play(m.FadeIn(shape))
        self.wait(0.5)

        first = tex(r"A = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}", size=44).move_to([3.7, 1.8, 0])
        self.play(m.FadeIn(first))
        self.play(m.Transform(grid, plane.grid(2, matrix=LEAN, color=BLUE)), m.Transform(shape, letter(LEAN)), run_time=2.2)
        self.wait(1)
        back = tex(r"A^{-1} = \begin{pmatrix} 1 & -1 \\ -1 & 2 \end{pmatrix}", size=44, color=GREEN).move_to([3.7, 0.4, 0])
        self.play(m.FadeIn(back))
        self.play(m.Transform(grid, plane.grid(2, color=BLUE)), m.Transform(shape, letter(SAME)), run_time=2.2)
        whole = tex(r"A^{-1} A = I", size=44, color=GREEN).move_to([3.7, -0.8, 0])
        self.play(m.FadeIn(whole))
        self.wait(1.6)

        self.play(m.FadeOut(first), m.FadeOut(back), m.FadeOut(whole))
        second = tex(r"C = \begin{pmatrix} 2 & 1 \\ 1 & \frac{1}{2} \end{pmatrix}", size=44).move_to([3.7, 1.8, 0])
        self.play(m.FadeIn(second))
        self.play(m.Transform(grid, plane.grid(2, matrix=FLAT, color=BLUE)), m.Transform(shape, letter(FLAT, RED)), run_time=2.2)
        lost = words("la letra quedó en una recta", size=32, color=RED).move_to([3.7, 0.5, 0])
        none = words("muchos puntos cayeron en el mismo:", size=30, color=MUTED).move_to([3.7, -0.3, 0])
        why = words("no hay cómo saber de dónde venían", size=30, color=MUTED).next_to(none, m.DOWN, buff=0.18)
        self.play(m.FadeIn(lost))
        self.play(m.FadeIn(none), m.FadeIn(why))
        self.wait(1.4)
        end = words("Hay inversa solo si la matriz no aplasta", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
