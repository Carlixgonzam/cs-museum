import manimgx as m
import numpy as np

from style import AMBER, INK, MUTED, RED, Piece, tex, words

ROWS = [
    "01101001",
    "11001011",
    "00011101",
    "10110010",
    "01010111",
    "11100100",
]
STEP = 0.62
LEFT = -4.6
TOP = 1.9
D_ROW = TOP - (len(ROWS) + 1.2) * STEP


def spot(row_y, col):
    return np.array([LEFT + col * STEP, row_y, 0.0])


class Cantor(Piece):
    def construct(self):
        intro = words("Supongamos que todas las sucesiones de ceros y unos caben en una lista", size=30,
                      color=MUTED).to_edge(m.UP, buff=0.5)
        self.play(m.FadeIn(intro, shift=0.1 * m.DOWN))

        grid = []
        rows = []
        for i, bits in enumerate(ROWS):
            y = TOP - i * STEP
            name = tex(f"s_{i + 1}", size=36, color=MUTED).move_to(spot(y, -1.4))
            digits = [tex(b, size=36).move_to(spot(y, j)) for j, b in enumerate(bits)]
            tail = tex(r"\cdots", size=36, color=MUTED).move_to(spot(y, len(bits) + 0.2))
            grid.append(digits)
            rows.append(m.VGroup(name, *digits, tail))
        dots = tex(r"\vdots", size=36, color=MUTED).move_to(spot(TOP - len(ROWS) * STEP + 0.1, 2.5))
        self.play(m.LaggedStart(*(m.FadeIn(row, shift=0.15 * m.RIGHT) for row in rows), lag_ratio=0.2),
                  run_time=2.2)
        self.play(m.FadeIn(dots))
        self.wait(1.2)

        boxes = [m.Square(side_length=0.5, stroke_color=AMBER, stroke_width=4).move_to(grid[i][i])
                 for i in range(len(ROWS))]
        self.play(m.LaggedStart(*(m.Create(box) for box in boxes), lag_ratio=0.25),
                  *(grid[i][i].animate.set_color(AMBER) for i in range(len(ROWS))), run_time=2.0)
        self.wait(0.8)

        d_name = tex("d", size=40, color=AMBER).move_to(spot(D_ROW, -1.4))
        rule = tex(r"d_n = 1 - s_n(n)", size=36, color=MUTED).move_to([4.2, TOP, 0])
        self.play(m.FadeIn(d_name), m.Write(rule))
        d_digits = []
        for i, bits in enumerate(ROWS):
            copy = grid[i][i].copy()
            flipped = tex("1" if bits[i] == "0" else "0", size=40, color=AMBER).move_to(spot(D_ROW, i))
            self.play(copy.animate.move_to(flipped), run_time=0.5 if i < 2 else 0.35)
            self.play(m.Transform(copy, flipped), run_time=0.4 if i < 2 else 0.25)
            d_digits.append(copy)
        d_tail = tex(r"\cdots", size=36, color=MUTED).move_to(spot(D_ROW, len(ROWS) + 0.2))
        self.play(m.FadeIn(d_tail))
        self.wait(1.0)

        for i in range(len(ROWS)):
            pair = [grid[i][i], d_digits[i]]
            mark = tex(rf"d \neq s_{i + 1}", size=36, color=RED).move_to([4.2, TOP - 0.9 - 0.5 * i, 0])
            self.play(*(m.Indicate(mob, color=RED, scale_factor=1.35) for mob in pair), m.FadeIn(mark),
                      run_time=0.7 if i < 2 else 0.45)

        verdict = words(r"$d$ no está en la lista", size=36).move_to([4.2, D_ROW + 0.1, 0])
        self.play(m.Write(verdict), run_time=1.2)
        self.wait(1.5)

        final = tex(r"\{0, 1\}^{\mathbb{N}} \text{ no es numerable}", size=40, color=AMBER)
        final.next_to(verdict, m.DOWN, buff=0.45)
        self.play(m.Write(final), run_time=1.6)
        self.wait(3)
