import manimgx as m

BG = "#000000"
INK = "#FFFFFF"
MUTED = "#8B949E"
DIM = "#3A414A"
BLUE = "#3B7DD8"
DEEP = "#2D5F8A"
TEAL = "#1F9E89"
GREEN = "#5CC48E"
AMBER = "#F7D96F"
ORANGE = "#C8734A"
RED = "#E06C5E"
PURPLE = "#8E5CC4"

RAINBOW = [BLUE, TEAL, GREEN, AMBER, ORANGE, RED, PURPLE]


def tex(*parts, size=40, color=INK):
    return m.MathTex(*parts, font_size=size, color=color)


def words(s, size=32, color=INK):
    return m.Tex(s, font_size=size, color=color)


class Piece(m.Scene):
    def setup(self):
        self.camera.background_color = BG


class Plane:
    def __init__(self, center=(0, 0), unit=0.8):
        self.center = center
        self.unit = unit

    def at(self, x, y):
        return [self.center[0] + self.unit * x, self.center[1] + self.unit * y, 0]

    def arrow(self, x, y, color, start=(0, 0), width=6):
        return m.Arrow(self.at(*start), self.at(x, y), buff=0, color=color, stroke_width=width,
                       max_tip_length_to_length_ratio=0.2, tip_length=0.22)

    def grid(self, reach, matrix=((1, 0), (0, 1)), color=DIM):
        (a, b), (c, d) = matrix

        def moved(x, y):
            return self.at(a * x + b * y, c * x + d * y)

        lines = m.VGroup()
        for k in range(-reach, reach + 1):
            width = 2.6 if k == 0 else 1.2
            shade = MUTED if k == 0 else color
            lines.add(m.Line(moved(k, -reach), moved(k, reach), color=shade, stroke_width=width))
            lines.add(m.Line(moved(-reach, k), moved(reach, k), color=shade, stroke_width=width))
        return lines


def matrix(rows, colors=None, size=48, gap=1.0):
    line = size / 66
    across = len(rows[0])
    cells = m.VGroup()
    for i, row in enumerate(rows):
        for j, value in enumerate(row):
            shade = colors[j] if colors else INK
            spot = [(j - (across - 1) / 2) * gap, ((len(rows) - 1) / 2 - i) * line, 0]
            cells.add(tex(str(value), size=size, color=shade).move_to(spot))
    tall = len(rows) * line + 0.15
    side = across * gap / 2 + 0.05
    edges = m.VGroup()
    for sign in (-1, 1):
        edges.add(m.VMobject(color=INK, stroke_width=3).set_points_as_corners([
            [sign * (side - 0.13), tall / 2, 0], [sign * side, tall / 2, 0],
            [sign * side, -tall / 2, 0], [sign * (side - 0.13), -tall / 2, 0],
        ]))
    return m.VGroup(cells, edges)
