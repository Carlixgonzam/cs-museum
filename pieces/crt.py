import manimgx as m
import numpy as np

from style import AMBER, BLUE, DIM, INK, MUTED, RED, TEAL, Piece, tex, words


class Table:
    def __init__(self, rows, cols, center, cell_w=1.05, cell_h=0.9):
        self.rows, self.cols = rows, cols
        self.cell_w, self.cell_h = cell_w, cell_h
        self.top_left = np.array(center) + np.array([-cols * cell_w / 2, rows * cell_h / 2, 0.0])
        self.cells = {
            (r, c): m.Rectangle(width=cell_w, height=cell_h, stroke_color=DIM, stroke_width=2).move_to(self.at(r, c))
            for r in range(rows) for c in range(cols)
        }
        self.col_heads = m.VGroup(*(tex(str(c), size=28, color=MUTED).next_to(self.cells[0, c], m.UP, buff=0.18)
                                    for c in range(cols)))
        self.row_heads = m.VGroup(*(tex(str(r), size=28, color=MUTED).next_to(self.cells[r, 0], m.LEFT, buff=0.22)
                                    for r in range(rows)))
        self.col_title = tex(rf"n \bmod {cols}", size=32, color=TEAL).next_to(self.col_heads, m.UP, buff=0.25)
        self.row_title = tex(rf"n \bmod {rows}", size=32, color=BLUE).rotate(np.pi / 2)
        self.row_title.next_to(self.row_heads, m.LEFT, buff=0.3)

    def at(self, r, c):
        return self.top_left + np.array([(c + 0.5) * self.cell_w, -(r + 0.5) * self.cell_h, 0.0])

    def frame(self):
        return m.VGroup(*self.cells.values(), self.col_heads, self.row_heads, self.col_title, self.row_title)

    def row_band(self, r, color):
        return m.Rectangle(width=self.cols * self.cell_w, height=self.cell_h, stroke_width=0, fill_color=color,
                           fill_opacity=0.22).move_to((self.at(r, 0) + self.at(r, self.cols - 1)) / 2).set_z_index(-1)

    def col_band(self, c, color):
        return m.Rectangle(width=self.cell_w, height=self.rows * self.cell_h, stroke_width=0, fill_color=color,
                           fill_opacity=0.22).move_to((self.at(0, c) + self.at(self.rows - 1, c)) / 2).set_z_index(-1)


class ChineseRemainder(Piece):
    def fill(self, table, count, counter_at, fast_after=5):
        cursor = m.Rectangle(width=table.cell_w, height=table.cell_h, stroke_color=AMBER, stroke_width=5)
        counter = None
        numbers = {}
        for n in range(count):
            cell = (n % table.rows, n % table.cols)
            label = tex(f"n = {n}", size=44).move_to(counter_at, aligned_edge=m.LEFT)
            speed = 0.8 if n < fast_after else 0.4
            if counter is None:
                cursor.move_to(table.at(*cell))
                self.play(m.FadeIn(label), m.Create(cursor), run_time=speed)
            else:
                self.play(m.Transform(counter, label), cursor.animate.move_to(table.at(*cell)), run_time=speed)
                label = counter
            counter = label
            if cell in numbers:
                return cursor, counter, numbers, cell
            number = tex(str(n), size=36).move_to(table.at(*cell))
            self.play(m.TransformFromCopy(counter, number), run_time=speed)
            numbers[cell] = number
        return cursor, counter, numbers, None

    def construct(self):
        table = Table(3, 5, center=[-2.4, -0.4, 0])
        self.play(m.LaggedStart(*(m.Create(cell) for cell in table.cells.values()), lag_ratio=0.03), run_time=1.2)
        self.play(m.FadeIn(table.col_heads), m.FadeIn(table.row_heads), m.Write(table.col_title),
                  m.Write(table.row_title), run_time=1.2)
        self.wait(0.6)

        cursor, counter, numbers, _ = self.fill(table, 15, counter_at=[2.2, 1.6, 0])
        self.play(m.FadeOut(cursor), m.FadeOut(counter), run_time=0.6)

        claim = tex(r"\mathbb{Z}_{15}", r"\;\longleftrightarrow\;", r"\mathbb{Z}_3 \times \mathbb{Z}_5", size=44)
        claim.move_to([3.6, 1.6, 0])
        once = words("cada casilla, una sola vez", size=32, color=MUTED).next_to(claim, m.DOWN, buff=0.35)
        self.play(m.Write(claim), run_time=1.4)
        self.play(m.FadeIn(once, shift=0.1 * m.UP))
        self.wait(1.4)

        system = tex(r"x \equiv 2 \pmod 3", r"\\", r"x \equiv 3 \pmod 5", size=40)
        system[0].set_color(BLUE)
        system[2].set_color(TEAL)
        system.next_to(once, m.DOWN, buff=0.8)
        self.play(m.Write(system[0]), m.FadeIn(table.row_band(2, BLUE)), run_time=1.0)
        self.play(m.Write(system[2]), m.FadeIn(table.col_band(3, TEAL)), run_time=1.0)
        answer_cell = numbers[2, 3]
        answer = tex(r"x \equiv 8 \pmod{15}", size=44, color=AMBER).next_to(system, m.DOWN, buff=0.5)
        self.play(answer_cell.animate.set_color(AMBER).scale(1.3), m.Flash(answer_cell, color=AMBER), run_time=0.8)
        self.play(m.TransformFromCopy(answer_cell, answer), run_time=1.2)
        self.wait(2.5)

        self.play(*(m.FadeOut(mob) for mob in self.mobjects), run_time=1.0)

        small = Table(2, 4, center=[-2.4, -0.2, 0], cell_w=1.2, cell_h=1.0)
        self.play(m.FadeIn(small.frame()), run_time=1.0)
        cursor, counter, numbers, clash = self.fill(small, 8, counter_at=[2.2, 1.6, 0], fast_after=8)
        self.play(m.Indicate(numbers[clash], color=RED, scale_factor=1.4), cursor.animate.set_stroke(RED),
                  run_time=1.0)
        empty = [cell for cell in small.cells if cell not in numbers]
        self.play(*(small.cells[cell].animate.set_fill(RED, opacity=0.18) for cell in empty), run_time=0.8)

        reason = tex(r"\operatorname{mcd}(2, 4) = 2", size=44).move_to([3.4, 0.4, 0])
        note = words("la diagonal vuelve antes de llenar la tabla", size=30, color=MUTED)
        note.next_to(reason, m.DOWN, buff=0.35)
        self.play(m.Write(reason), run_time=1.0)
        self.play(m.FadeIn(note, shift=0.1 * m.UP))
        self.wait(3)
