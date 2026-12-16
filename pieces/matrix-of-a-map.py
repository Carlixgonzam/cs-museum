import manimgx as m
from style import Piece, matrix, tex, words, MUTED, DIM, BLUE, TEAL, AMBER, GREEN

CENTER = (-2.7, -0.4)
WIDE = 1.15
TALL = 0.62


def at(x, y):
    return [CENTER[0] + WIDE * x, CENTER[1] + TALL * y, 0]


def p(x):
    return -1 + 2 * x + x * x


def slope(x):
    return 2 + 2 * x


class Room(Piece):
    def construct(self):
        title = words("Derivar es una transformación lineal", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(
            m.Line(at(-3.1, 0), at(1.5, 0), color=DIM, stroke_width=2),
            m.Line(at(0, -4.3), at(0, 4.3), color=DIM, stroke_width=2),
        )
        curve = m.ParametricFunction(lambda t: at(t, p(t)), t_range=[-3.1, 1.15, 0.02], color=BLUE, stroke_width=5)
        place = m.ValueTracker(-2.9)

        def touch():
            x = place.get_value()
            reach = 0.55 / (1 + 0.12 * abs(slope(x)))
            return m.Line(at(x - reach, p(x) - reach * slope(x)), at(x + reach, p(x) + reach * slope(x)), color=AMBER, stroke_width=4)

        tangent = m.always_redraw(touch)
        dot = m.always_redraw(lambda: m.Dot(at(place.get_value(), slope(place.get_value())), radius=0.09, color=TEAL).set_z_index(4))
        trail = m.always_redraw(lambda: m.Line(at(-2.9, slope(-2.9)), at(place.get_value() + 0.001, slope(place.get_value() + 0.001)), color=TEAL, stroke_width=5))
        before = tex("p = -1 + 2x + x^2", size=42, color=BLUE).move_to([3.8, 2.1, 0])
        after = tex("p' = 2 + 2x", size=42, color=TEAL).move_to([3.8, 1.5, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(before))
        self.play(m.Create(curve), run_time=1.4)
        self.play(m.FadeIn(tangent), m.FadeIn(trail), m.FadeIn(dot))
        self.play(place.animate.set_value(1), m.FadeIn(after), run_time=3.4)
        self.wait(0.8)

        rules = m.VGroup(
            tex("1 \\mapsto 0", size=40),
            tex("x \\mapsto 1", size=40),
            tex("x^2 \\mapsto 2x", size=40),
        ).arrange(m.RIGHT, buff=0.7).move_to([3.8, 0.75, 0])
        self.play(m.LaggedStart(*[m.FadeIn(r) for r in rules], lag_ratio=0.5), run_time=1.6)
        self.wait(0.6)
        table = matrix([[0, 1, 0], [0, 0, 2]], size=48, gap=0.8)
        vector = matrix([[-1], [2], [1]], colors=[BLUE], size=48, gap=0.9)
        equals = tex("=", size=48)
        result = matrix([[2], [2]], colors=[TEAL], size=48, gap=0.8)
        m.VGroup(table, vector, equals, result).arrange(m.RIGHT, buff=0.25).move_to([3.8, -1.2, 0])
        self.play(m.FadeIn(table[1]))
        for k in range(3):
            self.play(m.Indicate(rules[k], color=AMBER), m.FadeIn(table[0][k], table[0][k + 3]), run_time=0.9)
        columns = words("cada columna: los coeficientes de una derivada", size=28, color=MUTED).move_to([3.8, -3.05, 0])
        self.play(m.FadeIn(columns))
        self.wait(1)
        self.play(m.FadeIn(vector))
        self.play(m.FadeIn(equals), m.FadeIn(result))
        self.wait(1)
        end = words("Al escoger bases, hasta derivar es multiplicar por una matriz", size=34).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
