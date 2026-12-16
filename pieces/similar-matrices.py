import manimgx as m
from style import Piece, Plane, tex, words, MUTED, DIM, BLUE, TEAL, AMBER, GREEN

OWN = ((1, 1), (0, 1))
OWN_AFTER = ((2, 1), (0, 1))
PLAIN = ((1, 0), (0, 1))
PLAIN_AFTER = ((2, 0), (0, 1))


class Room(Piece):
    def construct(self):
        left = Plane(center=(-3.7, 0.65), unit=0.48)
        right = Plane(center=(3.7, 0.65), unit=0.54)
        title = words("La misma transformación, vista desde dos bases", size=36, color=MUTED).to_edge(m.UP, buff=0.45)

        def picture(plane, matrix):
            (a, b), (c, d) = matrix
            return m.VGroup(
                plane.grid(2, matrix=matrix, color=DIM),
                plane.arrow(a, c, BLUE),
                plane.arrow(b, d, TEAL),
                plane.arrow(a + b, c + d, AMBER, width=7),
            )

        here = picture(left, OWN)
        there = picture(right, PLAIN)
        here_name = words("en el plano: $b_1 = (1, 0)$, $b_2 = (1, 1)$", size=28, color=MUTED).move_to([-3.7, 2.35, 0])
        there_name = words("en coordenadas de esa base", size=28, color=MUTED).move_to([3.7, 2.35, 0])
        self.play(m.FadeIn(title))
        self.play(m.FadeIn(here), m.FadeIn(here_name))
        self.wait(0.6)
        self.play(m.TransformFromCopy(here, there), m.FadeIn(there_name), run_time=1.8)
        self.wait(1)

        first = tex(r"A = \begin{pmatrix} 2 & -1 \\ 0 & 1 \end{pmatrix}", size=44).move_to([-3.7, -1.75, 0])
        second = tex(r"B = \begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}", size=44).move_to([3.7, -1.75, 0])
        self.play(m.FadeIn(first), m.FadeIn(second))
        self.play(m.Transform(here, picture(left, OWN_AFTER)), m.Transform(there, picture(right, PLAIN_AFTER)), run_time=3)
        both = words("$b_1$ se duplica y $b_2$ queda igual", size=30, color=MUTED).move_to([0, -0.95, 0])
        self.play(m.FadeIn(both))
        self.wait(1.6)
        link = tex(r"B = C^{-1} A\, C", size=48, color=GREEN).move_to([0, -1.75, 0])
        self.play(m.FadeIn(link))
        self.wait(1.2)
        shared = tex(r"\det = 2", r"\qquad", r"\text{traza} = 3", r"\qquad", r"\lambda = 2,\ 1", size=40).move_to([0, -3.05, 0])
        self.play(m.FadeIn(shared))
        end = words("Semejantes: cambian los números, no la transformación", size=36).to_edge(m.UP, buff=0.45)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
