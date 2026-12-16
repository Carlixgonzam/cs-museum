import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

LEFT, LOW, WIDE, TALL = -5.2, -2.7, 1.95, 0.98


def at(x, y):
    return [LEFT + WIDE * x, LOW + TALL * y, 0]


def f(x):
    return x * x + x + 1


def road(g, low, high, color):
    return m.VMobject(color=color, stroke_width=6).set_points_as_corners([at(low + (high - low) * k / 100, g(low + (high - low) * k / 100)) for k in range(101)]).set_z_index(2)


def ring(x, y, color):
    return m.Circle(radius=0.12, color=color, stroke_width=4, fill_color="#000000", fill_opacity=1).move_to(at(x, y)).set_z_index(5)


class Room(Piece):
    def construct(self):
        title = words("Acercarse a un punto sin llegar", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(at(-0.7, 0), at(1.9, 0), color=MUTED, stroke_width=2), m.Line(at(0, 0), at(0, 5.2), color=MUTED, stroke_width=2),
                        m.Line(at(1, -0.08), at(1, 0.08), color=MUTED, stroke_width=2), tex("1", size=30, color=MUTED).move_to(at(1, -0.35)))
        rule = tex(r"f(x) = \frac{x^3 - 1}{x - 1}", size=46).move_to([3.8, 1.9, 0])
        curve = road(f, -0.7, 1.6, BLUE)
        hole = ring(1, 3, BLUE)
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(rule))
        self.play(m.Create(curve), run_time=1.2)
        bad = words("en $x = 1$ queda $\\frac{0}{0}$: ahí no hay valor", size=28, color=RED).move_to([3.8, 1.0, 0])
        self.play(m.FadeIn(hole), m.FadeIn(bad))
        self.wait(0.6)
        gap = m.ValueTracker(0)

        def away():
            return 0.9 * 10 ** (-gap.get_value())

        def follower(side, color):
            spot = lambda: 1 + side * away() * (1 if side < 0 else 0.6)
            dot = m.always_redraw(lambda: m.Dot(at(spot(), f(spot())), radius=0.1, color=color).set_z_index(6))
            legs = m.always_redraw(lambda: m.VGroup(m.Line(at(spot(), 0), at(spot(), f(spot())), color=color, stroke_width=2),
                                                    m.Line(at(0, f(spot())), at(spot(), f(spot())), color=color, stroke_width=2)))
            return spot, dot, legs

        before, one, first = follower(-1, GREEN)
        after, two, second = follower(1, AMBER)
        heads = m.VGroup(tex("x", size=38, color=MUTED).move_to([2.7, 0.2, 0]), tex("f(x)", size=38, color=MUTED).move_to([4.9, 0.2, 0]))

        def number(value, place, color):
            return m.always_redraw(lambda: m.DecimalNumber(value(), num_decimal_places=4, font_size=42, color=color).move_to(place))

        rows = [number(before, [2.7, -0.4, 0], GREEN), number(lambda: f(before()), [4.9, -0.4, 0], GREEN),
                number(after, [2.7, -1.0, 0], AMBER), number(lambda: f(after()), [4.9, -1.0, 0], AMBER)]
        self.play(*[m.FadeIn(part) for part in (one, two, first, second, heads, *rows)])
        self.play(gap.animate.set_value(3), run_time=5.5, rate_func=m.linear)
        answer = tex(r"\lim_{x \to 1} f(x) = 3", size=50, color=GREEN).move_to([3.8, -2.0, 0])
        mark = m.DashedLine(at(0, 3), at(1, 3), color=GREEN, stroke_width=3)
        height = tex("3", size=32, color=GREEN).move_to(at(-0.14, 3))
        self.play(m.FadeIn(answer), m.FadeIn(mark), m.FadeIn(height))
        self.wait(1.2)
        jump = tex(r"g(x) = \begin{cases} x + 1 \quad & x < 1 \\ x + 3 \quad & x \ge 1 \end{cases}", size=40).move_to([3.8, 1.6, 0])
        old = [curve, hole, one, two, first, second, mark, height, rule, bad, heads, *rows, answer]
        self.play(*[m.FadeOut(part) for part in old], run_time=0.7)
        low = road(lambda x: x + 1, -0.7, 1, GREEN)
        high = road(lambda x: x + 3, 1, 1.8, AMBER)
        self.play(m.FadeIn(jump), m.Create(low), m.Create(high), run_time=1.2)
        self.play(m.FadeIn(ring(1, 2, GREEN)), m.FadeIn(m.Dot(at(1, 4), radius=0.12, color=AMBER).set_z_index(5)))
        left = tex(r"\lim_{x \to 1^-} g(x) = 2", size=44, color=GREEN).move_to([3.8, 0.1, 0])
        right = tex(r"\lim_{x \to 1^+} g(x) = 4", size=44, color=AMBER).move_to([3.8, -0.9, 0])
        self.play(m.FadeIn(left))
        self.play(m.FadeIn(right))
        none = words("no coinciden: el límite en 1 no existe", size=30, color=RED).move_to([3.8, -2.0, 0])
        self.play(m.FadeIn(none))
        self.wait(1)
        end = words("Hay límite solo si los dos lados llegan al mismo valor", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
