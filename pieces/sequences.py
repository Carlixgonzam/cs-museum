import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

LEFT, LOW, WIDE, TALL = -6.3, -2.6, 0.185, 4.4


def at(n, value):
    return [LEFT + WIDE * n, LOW + TALL * (value - 2), 0]


def term(n):
    return (1 + 1 / n) ** n


class Room(Piece):
    def construct(self):
        title = words("Una lista que sube sin pasarse de un techo", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(at(0, 1.95), at(31, 1.95), color=MUTED, stroke_width=2), m.Line(at(0, 1.95), at(0, 3.05), color=MUTED, stroke_width=2))
        for n in (1, 10, 20, 30):
            axes.add(tex(str(n), size=28, color=MUTED).move_to(at(n, 1.89)))
        axes.add(tex("2", size=28, color=MUTED).move_to(at(-1.3, 2)), tex("3", size=28, color=MUTED).move_to(at(-1.3, 3)))
        roof = m.DashedLine(at(0, 3), at(31, 3), color=RED, stroke_width=3)
        rule = tex(r"a_n = \left(1 + \frac{1}{n}\right)^n", size=48).move_to([3.8, 1.9, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(rule))
        dots = [m.Dot(at(n, term(n)), radius=0.075, color=BLUE).set_z_index(4) for n in range(1, 31)]
        count = m.ValueTracker(1)
        which = m.always_redraw(lambda: tex(f"a_{{{round(count.get_value())}}} =", size=46, color=BLUE).move_to([3.0, 0.75, 0]))
        value = m.always_redraw(lambda: m.DecimalNumber(term(round(count.get_value())), num_decimal_places=4, font_size=50, color=BLUE).move_to([4.75, 0.82, 0]))
        self.play(m.FadeIn(dots[0]), m.FadeIn(which), m.FadeIn(value))
        for n in (2, 3, 4):
            self.play(m.FadeIn(dots[n - 1]), count.animate.set_value(n), run_time=0.45)
        self.play(m.LaggedStart(*[m.FadeIn(dot) for dot in dots[4:]], lag_ratio=0.5), count.animate.set_value(30), run_time=3, rate_func=m.linear)
        grows = words("siempre sube, y nunca pasa de 3", size=30, color=RED).move_to([3.8, 0.05, 0])
        self.play(m.FadeIn(roof), m.FadeIn(grows))
        self.wait(0.6)
        line = m.Line(at(0, math.e), at(31, math.e), color=AMBER, stroke_width=3)
        name = tex("e", size=40, color=AMBER).move_to(at(-1.3, math.e))
        must = words("entonces tiene que acercarse a algún número", size=28, color=MUTED).move_to([3.8, -0.5, 0])
        self.play(m.FadeIn(must))
        self.play(m.Create(line), m.FadeIn(name))
        self.wait(0.5)
        shown = None
        for gap in (0.2, 0.1, 0.05):
            first = next(n for n in range(1, 1000) if math.e - term(n) < gap)
            band = m.Polygon(at(0, math.e - gap), at(31, math.e - gap), at(31, math.e + gap), at(0, math.e + gap), color=AMBER, fill_color=AMBER,
                             fill_opacity=0.22, stroke_width=1)
            near = tex(rf"\varepsilon = {gap}: \quad n \ge {first}", size=44, color=AMBER).move_to([3.8, -1.4, 0])
            inside = [dot.animate.set_color(GREEN if n >= first else BLUE) for n, dot in enumerate(dots, 1)]
            if shown:
                self.play(m.Transform(shown[0], band), m.FadeOut(shown[1], run_time=0.3), m.FadeIn(near), *inside, run_time=1)
                shown = (shown[0], near)
            else:
                self.play(m.FadeIn(band), m.FadeIn(near), *inside, run_time=1)
                shown = (band, near)
            self.wait(0.9)
        law = tex(r"\lim_{n \to \infty} \left(1 + \frac{1}{n}\right)^n = e \approx 2.71828", size=42, color=GREEN).move_to([3.8, -2.6, 0])
        self.play(m.FadeIn(law))
        self.wait(0.8)
        end = words("Por angosta que sea la franja, desde algún término todos quedan adentro", size=33).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
