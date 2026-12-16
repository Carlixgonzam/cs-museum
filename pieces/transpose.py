import manimgx as m
from style import Piece, matrix, tex, words, INK, MUTED, DIM, BLUE, TEAL, AMBER, RED, GREEN

ROWS = [[1, 2, 3], [4, 5, 6]]
STEP = 0.95
CORNER = (-5.2, 1.5)


def spot(i, j):
    return [CORNER[0] + j * STEP, CORNER[1] - i * STEP, 0]


def edges(rows, columns):
    left, right = CORNER[0] - 0.55, CORNER[0] + (columns - 1) * STEP + 0.55
    top, bottom = CORNER[1] + 0.5, CORNER[1] - (rows - 1) * STEP - 0.5
    sides = m.VGroup()
    for x, inward in ((left, 0.18), (right, -0.18)):
        sides.add(m.VMobject(color=INK, stroke_width=3).set_points_as_corners(
            [[x + inward, top, 0], [x, top, 0], [x, bottom, 0], [x + inward, bottom, 0]]))
    return sides


def block(rows, columns, name, color):
    body = m.Rectangle(width=columns * 0.42, height=rows * 0.42, color=color, fill_color=color, fill_opacity=0.3, stroke_width=2.5)
    label = tex(name, size=36, color=color)
    if label.width > body.width - 0.15:
        label.scale_to_fit_width(body.width - 0.15)
    size = tex(rf"{rows} \times {columns}", size=28, color=MUTED).next_to(body, m.DOWN, buff=0.15)
    return m.VGroup(body, label.move_to(body), size)


class Room(Piece):
    def construct(self):
        title = words("Las filas pasan a ser columnas", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        cells = {}
        for i, row in enumerate(ROWS):
            for j, value in enumerate(row):
                cells[i, j] = tex(str(value), size=60, color=(BLUE, TEAL)[i]).move_to(spot(i, j))
        sides = edges(2, 3)
        name = tex("A", size=48).move_to([-4.2, -1.6, 0])
        self.play(m.FadeIn(title), m.FadeIn(sides), *[m.FadeIn(c) for c in cells.values()])
        self.play(m.FadeIn(name))
        mirror = m.DashedLine([CORNER[0] - 0.8, CORNER[1] + 0.8, 0], [CORNER[0] + 2.7, CORNER[1] - 2.7, 0], color=AMBER, stroke_width=3)
        self.play(m.Create(mirror))
        self.wait(0.6)
        turned = tex("A^t", size=48).move_to([-4.2, -2.6, 0])
        self.play(*[c.animate.move_to(spot(j, i)) for (i, j), c in cells.items()], m.Transform(sides, edges(3, 2)),
                  m.FadeOut(name), m.FadeIn(turned), run_time=2.2)
        self.wait(1.2)

        same = matrix([[2, 1], [1, 3]], size=60).move_to([3.2, 0.9, 0])
        equal = tex("S^t = S", size=42, color=GREEN).next_to(same, m.DOWN, buff=0.35)
        note = words("simétrica: no cambia", size=28, color=MUTED).next_to(equal, m.DOWN, buff=0.2)
        self.play(m.FadeIn(same))
        self.play(same[0][1].animate.move_to(same[0][2]), same[0][2].animate.move_to(same[0][1]), run_time=1.4)
        self.play(m.FadeIn(equal), m.FadeIn(note))
        self.wait(1.2)

        second = words("¿Y la transpuesta de un producto?", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        old = m.VGroup(sides, *cells.values(), mirror, turned, same, equal, note)
        self.play(m.FadeOut(old), m.FadeOut(title), m.FadeIn(second))
        first_row = m.VGroup(block(2, 3, "A", BLUE), block(3, 4, "B", TEAL), tex("=", size=44), block(2, 4, "AB", AMBER)).arrange(m.RIGHT, buff=0.45).move_to([0, 1.5, 0])
        self.play(m.FadeIn(first_row))
        self.wait(1)
        wrong = m.VGroup(block(3, 2, "A^t", BLUE), block(4, 3, "B^t", TEAL)).arrange(m.RIGHT, buff=0.45).move_to([-4.0, -1.5, 0])
        bad = words("2 y 4: no encajan", size=30, color=RED).next_to(wrong, m.RIGHT, buff=0.35)
        self.play(m.FadeIn(wrong))
        self.play(m.FadeIn(bad))
        self.wait(1.2)
        right = m.VGroup(block(4, 3, "B^t", TEAL), block(3, 2, "A^t", BLUE), tex("=", size=44), block(4, 2, "(AB)^t", AMBER)).arrange(m.RIGHT, buff=0.45).move_to([0, -1.5, 0])
        self.play(m.FadeOut(wrong), m.FadeOut(bad))
        self.play(m.FadeIn(right))
        end = words("Al transponer un producto, el orden se invierte", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(second), m.FadeIn(end))
        self.wait(3)
