import manimgx as m
from style import Piece, matrix, tex, words, INK, MUTED, DIM, BLUE, AMBER, GREEN, RED

ROWS = [[2, 1, 0], [1, 3, 1], [0, 1, 2]]
TERMS = [
    (r"2\,(3 \cdot 2 - 1 \cdot 1)", "= 10"),
    (r"-\,1\,(1 \cdot 2 - 1 \cdot 0)", "= -2"),
    (r"+\,0\,(1 \cdot 1 - 3 \cdot 0)", "= 0"),
]


class Room(Piece):
    def construct(self):
        title = words("Un número que sale de toda la matriz", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        table = matrix(ROWS, size=64, gap=1.15).move_to([-3.7, 0.5, 0])
        cells = table[0]
        self.play(m.FadeIn(title), m.FadeIn(table))
        self.wait(0.6)

        lines = m.VGroup()
        for j, (term, value) in enumerate(TERMS):
            changes = []
            for k, cell in enumerate(cells):
                row, column = divmod(k, 3)
                shade = AMBER if k == j else BLUE if row and column != j else DIM
                changes.append(cell.animate.set_color(shade))
            line = m.VGroup(tex(term, size=42), tex(value, size=42, color=AMBER)).arrange(m.RIGHT, buff=0.3)
            line.move_to([3.4, 1.7 - 0.85 * j, 0])
            self.play(*changes, run_time=0.8)
            self.play(m.FadeIn(line))
            self.wait(1)
            lines.add(line)
        result = tex(r"\det A = 8", size=56, color=GREEN).move_to([3.4, -1.1, 0])
        self.play(m.FadeIn(result), *[cell.animate.set_color(INK) for cell in cells])
        self.wait(1.4)

        second = words("¿Qué le pasa si cambian las filas?", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(lines), m.FadeOut(title), m.FadeIn(second), result.animate.move_to([3.4, 1.7, 0]))
        rows = [m.VGroup(*cells[i * 3:i * 3 + 3]) for i in range(3)]
        top, middle = rows[0].get_center(), rows[1].get_center()
        swap = words("cambiar dos filas de lugar", size=32).move_to([3.4, 0.6, 0])
        minus = tex(r"\det = -8", size=48, color=RED).move_to([3.4, -0.1, 0])
        self.play(m.FadeIn(swap), rows[0].animate.set_color(AMBER), rows[1].animate.set_color(BLUE))
        self.play(rows[0].animate.move_to(middle), rows[1].animate.move_to(top), run_time=1.4)
        self.play(m.FadeIn(minus))
        self.wait(1.2)
        self.play(rows[0].animate.move_to(top).set_color(INK), rows[1].animate.move_to(middle).set_color(INK), run_time=1.2)

        add = words("sumarle a una fila un múltiplo de otra", size=32).move_to([3.4, -1.2, 0])
        same = tex(r"\det = 8", size=48, color=GREEN).move_to([3.4, -1.9, 0])
        operation = tex("F_3 + 2F_1", size=42, color=AMBER).next_to(table, m.DOWN, buff=0.45)
        changed = matrix([ROWS[0], ROWS[1], [4, 3, 2]], size=64, gap=1.15).move_to(table)[0]
        self.play(m.FadeIn(add), m.FadeIn(operation), rows[0].animate.set_color(AMBER))
        self.play(*[m.FadeOut(cells[k]) for k in (6, 7, 8)], *[m.FadeIn(changed[k].set_color(AMBER)) for k in (6, 7, 8)], run_time=1)
        self.play(m.FadeIn(same))
        self.wait(1.2)
        end = words("Si el determinante no es cero, la matriz tiene inversa", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(second), m.FadeIn(end))
        self.wait(3)
