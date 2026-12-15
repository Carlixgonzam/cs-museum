import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, AMBER, GREEN

STEPS = [(45, 22, 1), (22, 11, 0), (11, 5, 1), (5, 2, 1), (2, 1, 0), (1, 0, 1)]


class Room(Piece):
    def construct(self):
        title = words("Escribir 45 en base 2: dividir y guardar el resto", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        self.play(m.FadeIn(title))
        rows = m.VGroup()
        rests = m.VGroup()
        for i, (n, q, r) in enumerate(STEPS):
            row = tex(rf"{n} = 2 \cdot {q} + ", str(r), size=38).move_to([-2.4, 2.0 - 0.72 * i, 0], aligned_edge=m.LEFT)
            row.shift(m.LEFT * 2.0)
            row[1].set_color(AMBER)
            rows.add(row)
            rests.add(row[1])
            self.play(m.Write(row), run_time=0.8)
        self.wait(0.8)

        arrow = m.Arrow([-1.2, -1.9, 0], [-1.2, 2.1, 0], buff=0, color=TEAL, stroke_width=4).next_to(rows, m.RIGHT, buff=0.5)
        read = words("se lee de abajo hacia arriba", size=30, color=TEAL).next_to(arrow, m.RIGHT, buff=0.3).shift(m.UP * 1.2)
        self.play(m.GrowArrow(arrow), m.FadeIn(read))
        digits = m.VGroup(*[tex(str(r), size=60, color=AMBER) for _, _, r in reversed(STEPS)]).arrange(m.RIGHT, buff=0.25).move_to([3.4, -0.2, 0])
        self.play(*[m.TransformFromCopy(rests[len(STEPS) - 1 - i], digits[i]) for i in range(len(STEPS))], run_time=1.8)
        base = tex(r"_2", size=44, color=AMBER).next_to(digits, m.RIGHT, buff=0.1).shift(m.DOWN * 0.25)
        self.play(m.FadeIn(base))
        self.wait(1)

        weights = m.VGroup(*[tex(str(2 ** (5 - i)), size=28, color=MUTED).next_to(digits[i], m.UP, buff=0.3) for i in range(6)])
        self.play(m.FadeIn(weights))
        check = tex(r"32 + 8 + 4 + 1 = 45", size=40, color=GREEN).next_to(digits, m.DOWN, buff=0.6)
        self.play(m.Write(check))
        end = words("Cada entero tiene una sola escritura en base $b$", size=34).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, end))
        self.wait(3)
