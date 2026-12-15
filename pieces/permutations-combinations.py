import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, GREEN, AMBER, ORANGE, RED

LETTERS = "ABCD"
COLORS = [BLUE, TEAL, GREEN, AMBER, ORANGE, RED]


class Room(Piece):
    def construct(self):
        title = words("Escoger 2 de 4 letras, en orden", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        self.play(m.FadeIn(title))
        cells = {}
        for i, first in enumerate(LETTERS):
            others = [x for x in LETTERS if x != first]
            for j, second in enumerate(others):
                cells[first + second] = tex(first + second, size=40).move_to([-5.0 + j * 1.3, 1.5 - i * 0.9, 0])
        grid = m.VGroup(*cells.values())
        self.play(m.LaggedStart(*[m.FadeIn(c) for c in grid], lag_ratio=0.08), run_time=2)
        ordered = tex(r"4 \cdot 3 = 12", size=46).move_to([-3.7, -2.4, 0])
        self.play(m.Write(ordered))
        self.wait(2)

        second = words("Sin importar el orden, cada pareja sale dos veces", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, second))
        pairs = [a + b for i, a in enumerate(LETTERS) for b in LETTERS[i + 1:]]
        sets = m.VGroup()
        for k, (pair, color) in enumerate(zip(pairs, COLORS)):
            self.play(cells[pair].animate.set_color(color), cells[pair[::-1]].animate.set_color(color), run_time=0.45)
            sets.add(tex(r"\{" + pair[0] + "," + pair[1] + r"\}", size=40, color=color))
        sets.arrange_in_grid(rows=3, cols=2, buff=(0.9, 0.45)).move_to([3.4, 0.6, 0])
        self.play(*[m.TransformFromCopy(m.VGroup(cells[p], cells[p[::-1]]), s) for p, s in zip(pairs, sets)], run_time=1.6)
        self.wait(1.5)

        choose = tex(r"\binom{4}{2} = \frac{12}{2!} = 6", size=48, color=AMBER).move_to([3.4, -2.2, 0])
        self.play(m.Write(choose))
        self.wait(3)
