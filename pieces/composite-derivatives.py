import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

LEFT, UNIT = -6.4, 1.18
ROWS = (1.5, -0.4, -2.3)


def at(value, row):
    return [LEFT + UNIT * value, ROWS[row], 0]


class Room(Piece):
    def construct(self):
        title = words("Un cambio que pasa por dos máquinas", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        rulers = m.VGroup()
        for row in range(3):
            rulers.add(m.Line(at(0, row), at(5, row), color=MUTED, stroke_width=2))
            for value in range(6):
                rulers.add(m.Line([at(value, row)[0], ROWS[row] - 0.07, 0], [at(value, row)[0], ROWS[row] + 0.07, 0], color=MUTED, stroke_width=2))
        for value in range(6):
            rulers.add(tex(str(value), size=24, color=MUTED).move_to([at(value, 2)[0], ROWS[2] - 0.32, 0]))
        names = m.VGroup(*[tex(name, size=44, color=color).move_to([at(5, row)[0] + 0.45, ROWS[row], 0]) for row, (name, color) in enumerate((("x", AMBER), ("u", GREEN), ("y", BLUE)))])
        h = m.ValueTracker(0.8)
        step = h.get_value
        inner = [lambda x: 2 * x - 1.4]
        outer = [lambda u: 3 * u - 1.2]

        def ends():
            low, high = 1.0, 1.0 + step()
            return (low, high), (inner[0](low), inner[0](high)), (outer[0](inner[0](low)), outer[0](inner[0](high)))

        def bar(row, color):
            return m.always_redraw(lambda: m.Line(at(ends()[row][0], row), at(ends()[row][1] + 0.001, row), color=color, stroke_width=12).set_z_index(3))

        def veil(row, color):
            def draw():
                a, b = ends()[row], ends()[row + 1]
                return m.Polygon(at(a[0], row), at(a[1], row), at(b[1], row + 1), at(b[0], row + 1), color=color, fill_color=color, fill_opacity=0.18, stroke_width=1)
            return m.always_redraw(draw)

        bars = [bar(0, AMBER), bar(1, GREEN), bar(2, BLUE)]
        veils = [veil(0, GREEN), veil(1, BLUE)]
        h.set_value(0.6)
        first = tex("u = 2x - 1.4, \\quad y = 3u - 1.2", size=38, color=MUTED).move_to([3.95, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(rulers), m.FadeIn(names), m.FadeIn(first))
        self.play(m.FadeIn(bars[0]))
        twice = tex(r"\times 2", size=46, color=GREEN).move_to([2.1, 0.95, 0])
        thrice = tex(r"\times 3", size=46, color=BLUE).move_to([2.1, -1.2, 0])
        self.play(m.FadeIn(veils[0]), m.FadeIn(bars[1]), m.FadeIn(twice))
        self.play(m.FadeIn(veils[1]), m.FadeIn(bars[2]), m.FadeIn(thrice))
        six = words("en total, seis veces más", size=32).move_to([4.6, -0.1, 0])
        self.play(m.FadeIn(six))
        self.wait(1.2)
        self.play(*[m.FadeOut(part) for part in (*bars, *veils, first, twice, thrice, six)], run_time=0.5)
        inner[0] = lambda x: x * x + 1
        outer[0] = math.sqrt
        h.set_value(0.95)
        second = tex(r"y = \sqrt{x^2 + 1}", size=48).move_to([3.9, 2.1, 0])
        parts = tex(r"u = x^2 + 1, \quad y = \sqrt{u}", size=38, color=MUTED).move_to([3.9, 1.3, 0])
        self.play(m.FadeIn(second), m.FadeIn(parts), *[m.FadeIn(part) for part in (*bars, *veils)])

        def rate(top, low):
            spans = [b - a for a, b in ends()]
            return spans[top] / spans[low]

        def row(formula, color, level, top, low):
            return m.VGroup(tex(formula, size=34, color=color).move_to([3.0, level, 0]), m.always_redraw(lambda: m.DecimalNumber(rate(top, low), num_decimal_places=3, font_size=44, color=color).move_to([5.0, level, 0])))

        table = [row(r"\frac{\Delta u}{\Delta x} =", GREEN, 0.35, 1, 0), row(r"\frac{\Delta y}{\Delta u} =", BLUE, -0.65, 2, 1), row(r"\frac{\Delta y}{\Delta x} =", AMBER, -1.65, 2, 0)]
        for line in table:
            self.play(m.FadeIn(line), run_time=0.5)
        self.wait(0.4)
        self.play(h.animate.set_value(0.3), run_time=1.8)
        self.play(h.animate.set_value(0.002), run_time=1.8)
        rule = tex(r"\frac{dy}{dx}", "=", r"\frac{dy}{du}\,", r"\frac{du}{dx}", r"= \frac{1}{2\sqrt{u}} \cdot 2x", size=40).move_to([3.9, -2.9, 0])
        rule[0].set_color(AMBER)
        rule[2].set_color(BLUE)
        rule[3].set_color(GREEN)
        self.play(m.FadeIn(rule))
        self.wait(1.2)
        end = words("Las razones de cambio se multiplican, una por cada paso", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
