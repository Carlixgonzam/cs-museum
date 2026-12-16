import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, PURPLE, RED, INK

MIDDLE, GROUND, WIDE, TALL = -3.7, -0.95, 0.72, 0.38


def at(x, y):
    return [MIDDLE + WIDE * x, GROUND + TALL * y, 0]


def f(x):
    return 2 * x * x / (x * x - 1)


def road(low, high):
    return m.VMobject(color=BLUE, stroke_width=6).set_points_as_corners([at(low + (high - low) * k / 160, f(low + (high - low) * k / 160)) for k in range(161)]).set_z_index(3)


class Room(Piece):
    def construct(self):
        title = words("Dibujar una curva a partir de cinco preguntas", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(at(-4, 0), at(4, 0), color=MUTED, stroke_width=2), m.Line(at(0, -6), at(0, 8), color=MUTED, stroke_width=2))
        rule = tex(r"f(x) = \frac{2x^2}{x^2 - 1}", size=48, color=BLUE).move_to([3.8, 1.9, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(rule))

        def entry(name, formula, level, color):
            left = words(name, size=30, color=color)
            right = tex(formula, size=34)
            left.move_to([0.95 + left.width / 2, level, 0])
            right.move_to([3.3 + right.width / 2, level, 0])
            return m.VGroup(left, right)

        walls = m.VGroup(*[m.DashedLine(at(x, -6), at(x, 8), color=RED, stroke_width=3) for x in (-1, 1)])
        marks = m.VGroup(tex("-1", size=26, color=RED).move_to([at(-1, 0)[0] - 0.28, GROUND - 0.25, 0]), tex("1", size=26, color=RED).move_to([at(1, 0)[0] + 0.2, GROUND - 0.25, 0]))
        self.play(m.FadeIn(entry("dominio", r"x \ne -1, \quad x \ne 1", 0.8, RED)), m.FadeIn(walls), m.FadeIn(marks))
        self.wait(0.7)
        dot = m.Dot(at(0, 0), radius=0.11, color=AMBER).set_z_index(6)
        self.play(m.FadeIn(entry("cortes", r"f(0) = 0", 0.1, AMBER)), m.FadeIn(dot))
        self.wait(0.7)
        level = m.DashedLine(at(-4, 2), at(4, 2), color=PURPLE, stroke_width=3)
        two = tex("2", size=26, color=PURPLE).move_to([at(4, 0)[0] + 0.22, at(0, 2)[1], 0])
        self.play(m.FadeIn(entry("asíntotas", r"y = 2, \quad x = \pm 1", -0.6, PURPLE)), m.FadeIn(level), m.FadeIn(two))
        self.wait(0.7)

        def lean(x, up):
            side = 0.28 if up else -0.28
            return m.Arrow([at(x, 0)[0] - 0.28, -3.45 - side / 1.6, 0], [at(x, 0)[0] + 0.28, -3.45 + side / 1.6, 0], buff=0, color=GREEN, stroke_width=5, tip_length=0.16, max_tip_length_to_length_ratio=0.4)

        slopes = m.VGroup(lean(-2.5, True), lean(-0.5, True), lean(0.5, False), lean(2.5, False))
        self.play(m.FadeIn(entry("crecimiento", r"f'(x) = \frac{-4x}{(x^2 - 1)^2}", -1.45, GREEN)), m.FadeIn(slopes))
        self.wait(0.8)

        def bowl(x, up):
            size = 0.32
            return m.VMobject(color=ORANGE, stroke_width=5).set_points_as_corners([[at(x, 0)[0] + size * s / 10, at(0, height)[1] + (1 if up else -1) * 0.22 * ((s / 10) ** 2 - 0.5), 0] for s in range(-10, 11) for height in ((5.2 if up else -3.2),)])

        bends = m.VGroup(bowl(-2.5, True), bowl(0, False).shift([0.0, 0, 0]), bowl(2.5, True))
        self.play(m.FadeIn(entry("concavidad", r"f''(x) = \frac{12x^2 + 4}{(x^2 - 1)^3}", -2.45, ORANGE)), m.FadeIn(bends))
        self.wait(1)
        edge = (8 / 6) ** 0.5
        inner = (6 / 8) ** 0.5
        self.play(m.Create(road(-4, -edge)), run_time=1.3)
        self.play(m.Create(road(-inner, inner)), run_time=1.3)
        self.play(m.Create(road(edge, 4)), run_time=1.3)
        self.play(m.FadeOut(bends), run_time=0.4)
        self.wait(0.8)
        end = words("Cinco datos bastan para conocer la forma de la curva", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
