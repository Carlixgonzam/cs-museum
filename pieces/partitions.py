import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, AMBER, GREEN

PARTS = [[5], [4, 1], [3, 2], [3, 1, 1], [2, 2, 1], [2, 1, 1, 1], [1, 1, 1, 1, 1]]
SIZE = 0.2


def ferrers(parts, color=BLUE):
    rows = m.VGroup()
    for r, part in enumerate(parts):
        rows.add(*[m.Dot([c * SIZE * 1.6, -r * SIZE * 1.6, 0], radius=SIZE * 0.45, color=color) for c in range(part)])
    return rows


class Room(Piece):
    def construct(self):
        title = words("Las maneras de partir 5 en sumandos", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        self.play(m.FadeIn(title))
        columns = m.VGroup()
        for parts in PARTS:
            picture = ferrers(parts)
            label = tex("+".join(map(str, parts)), size=28, color=MUTED)
            column = m.VGroup(picture, label)
            label.next_to(picture, m.DOWN, buff=0.35)
            columns.add(column)
        columns.arrange(m.RIGHT, buff=0.55, aligned_edge=m.UP).move_to(m.UP * 0.9)
        for column in columns:
            self.play(m.FadeIn(column), run_time=0.6)
        count = tex(r"p(5) = 7", size=50, color=AMBER).move_to(m.DOWN * 1.3)
        self.play(m.Write(count))
        self.wait(1.2)

        second = words("Cada partición es un diagrama de puntos", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, second))
        pick = m.SurroundingRectangle(columns[1], color=TEAL, buff=0.15)
        self.play(m.Create(pick))
        self.wait(0.6)
        mirror = ferrers([4, 1], TEAL).move_to(m.DOWN * 2.0 + m.LEFT * 4.0)
        turned = ferrers([2, 1, 1, 1], AMBER).move_to(m.DOWN * 2.0 + m.RIGHT * 0.4)
        swap = m.Arrow(mirror.get_right(), turned.get_left(), buff=0.4, color=DIM)
        self.play(m.FadeOut(count), m.FadeIn(mirror))
        self.play(m.GrowArrow(swap), m.TransformFromCopy(mirror, turned), run_time=1.4)
        rows_to_columns = words("filas por columnas", size=28, color=MUTED).next_to(swap, m.UP, buff=0.15)
        self.play(m.FadeIn(rows_to_columns))
        note = words("$4+1$ se vuelve $2+1+1+1$: el conjugado", size=30, color=AMBER).move_to([3.6, -2.0, 0])
        self.play(m.FadeIn(note))
        self.wait(3)
