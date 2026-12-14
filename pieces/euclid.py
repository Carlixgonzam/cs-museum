import manimgx as m
import numpy as np

from style import AMBER, BG, BLUE, INK, MUTED, PURPLE, TEAL, Piece, tex, words

UNIT = 0.125
CORNER = np.array([-6.4, -1.9, 0.0])
COLORS = [BLUE, TEAL, PURPLE, AMBER]


def at(x, y):
    return CORNER + UNIT * np.array([x, y, 0.0])


def euclid_steps(a, b):
    x, y, w, h = 0, 0, a, b
    steps = []
    while w and h:
        big, small = max(w, h), min(w, h)
        q, r = divmod(big, small)
        if w >= h:
            squares = [(x + i * small, y) for i in range(q)]
            x, w = x + q * small, r
        else:
            squares = [(x, y + h - (i + 1) * small) for i in range(q)]
            h = r
        steps.append((big, q, small, r, squares))
    return steps


class Euclid(Piece):
    def construct(self):
        a, b = 52, 20
        title = tex(r"\operatorname{mcd}(52,\, 20)", size=50).to_edge(m.UP, buff=0.7)
        outline = m.Rectangle(width=a * UNIT, height=b * UNIT, stroke_color=INK, stroke_width=3)
        outline.move_to(at(a / 2, b / 2))
        width_label = tex("52", size=34, color=MUTED).next_to(outline, m.DOWN, buff=0.25)
        height_label = tex("20", size=34, color=MUTED).next_to(outline, m.LEFT, buff=0.25)

        self.play(m.Write(title))
        self.play(m.Create(outline), run_time=1.2)
        self.play(m.FadeIn(width_label, shift=0.1 * m.UP), m.FadeIn(height_label, shift=0.1 * m.RIGHT))
        self.wait(0.8)

        anchor = np.array([2.6, 1.7, 0.0])
        previous = None
        lines = []
        for i, (big, q, small, r, squares) in enumerate(euclid_steps(a, b)):
            color = COLORS[i % len(COLORS)]
            line = tex(str(big), "=", str(q), r"\cdot", str(small), "+", str(r), size=44)
            line[4].set_color(color)
            line.shift(anchor + 0.9 * i * m.DOWN - line[1].get_center())

            if previous is None:
                self.play(m.Write(line[0]), m.Write(line[4]), run_time=0.8)
            else:
                self.play(m.TransformFromCopy(previous[4], line[0]), m.TransformFromCopy(previous[6], line[4]),
                          previous[4].animate.set_color(MUTED), run_time=1.0)

            blocks = [
                m.Square(side_length=small * UNIT, fill_color=color, fill_opacity=0.9, stroke_color=BG,
                         stroke_width=4).move_to(at(sx + small / 2, sy + small / 2))
                for sx, sy in squares
            ]
            for block in blocks:
                self.play(m.GrowFromCenter(block), run_time=0.55 if small > 6 else 0.35)
            self.play(m.Write(m.VGroup(line[1], line[2], line[3], line[5], line[6])), run_time=0.9)
            self.wait(0.6)
            lines.append(line)
            previous = line

        last = lines[-1]
        answer = tex(r"\operatorname{mcd}(52,\, 20) = 4", size=50).move_to(title)
        self.play(m.Circumscribe(lines[-2][6], color=AMBER), lines[-2][6].animate.set_color(AMBER),
                  m.Indicate(last[4], color=AMBER), run_time=1.2)
        self.play(m.TransformMatchingTex(title, answer), run_time=1.0)
        self.wait(1.0)

        grid = m.VGroup(
            *(m.Line(at(x, 0), at(x, b), stroke_color=INK, stroke_width=1.5, stroke_opacity=0.55)
              for x in range(4, a, 4)),
            *(m.Line(at(0, y), at(a, y), stroke_color=INK, stroke_width=1.5, stroke_opacity=0.55)
              for y in range(4, b, 4)),
        )
        note = words("El último cuadrado cabe exacto en los dos lados", size=30, color=MUTED)
        note.next_to(outline, m.DOWN, buff=0.85).align_to(outline, m.LEFT)
        sides = tex(r"52 = 13 \cdot 4", r"\qquad", r"20 = 5 \cdot 4", size=40)
        sides.next_to(note, m.DOWN, buff=0.35).align_to(note, m.LEFT)

        self.play(m.FadeOut(width_label), m.FadeOut(height_label), run_time=0.5)
        self.play(m.LaggedStart(*(m.Create(line) for line in grid), lag_ratio=0.08), run_time=2.4)
        self.play(m.FadeIn(note, shift=0.1 * m.UP))
        self.play(m.Write(sides), run_time=1.4)
        self.wait(3)
