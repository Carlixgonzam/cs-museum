import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, AMBER, GREEN

CELL = 0.8


def place(n):
    row, col = divmod(n - 1, 6)
    return [-5.3 + col * CELL, 1.5 - row * CELL, 0]


class Room(Piece):
    def construct(self):
        title = words("Dos maneras de describir un conjunto", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        numbers = {n: tex(str(n), size=30, color=MUTED).move_to(place(n)) for n in range(1, 31)}
        self.play(m.FadeIn(title))
        self.play(m.LaggedStart(*[m.FadeIn(t) for t in numbers.values()], lag_ratio=0.03), run_time=1.5)

        b_text = tex(r"B = \{x : 2 \mid x \ \text{y}\ 3 \mid x\}", size=40).move_to([3.2, 1.6, 0])
        self.play(m.Write(b_text))
        twos = m.VGroup(*[m.Square(CELL * 0.86, stroke_color=BLUE, stroke_width=3).move_to(place(n)) for n in range(2, 31, 2)])
        self.play(m.LaggedStart(*[m.Create(s) for s in twos], lag_ratio=0.05), run_time=1.5)
        threes = m.VGroup(*[m.Circle(radius=CELL * 0.33, stroke_color=TEAL, stroke_width=3).move_to(place(n)) for n in range(3, 31, 3)])
        self.play(m.LaggedStart(*[m.Create(c) for c in threes], lag_ratio=0.05), run_time=1.5)
        both = [n for n in range(1, 31) if n % 6 == 0]
        self.play(*[numbers[n].animate.set_color(AMBER) for n in both])
        self.wait(1)

        a_text = tex(r"A = \{x : 6 \mid x\}", size=40).move_to([3.2, 0.6, 0])
        self.play(m.Write(a_text))
        sixes = m.VGroup(*[
            m.Square(CELL * 0.98, stroke_width=0, fill_color=AMBER, fill_opacity=0.25).move_to(place(n)).set_z_index(-1)
            for n in both
        ])
        self.play(m.FadeIn(sixes))
        self.wait(1)

        first = tex(r"A \subseteq B", size=40, color=GREEN).move_to([2.2, -0.7, 0])
        second = tex(r"B \subseteq A", size=40, color=GREEN).move_to([4.2, -0.7, 0])
        self.play(m.Write(first))
        self.wait(0.6)
        self.play(m.Write(second))
        self.wait(0.6)
        same = tex(r"A = B", size=56, color=AMBER).move_to([3.2, -1.9, 0])
        self.play(m.Write(same))
        end = words("Se prueba con las dos contenencias", size=34).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, end))
        self.wait(3)
