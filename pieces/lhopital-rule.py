import math
import manimgx as m
from style import Piece, tex, words, MUTED, BLUE, GREEN, AMBER, INK

MIDDLE, GROUND, WIDE, TALL = -3.7, -1.6, 2.6, 1.6


def f(x):
    return math.exp(2 * x) - 1


class Room(Piece):
    def construct(self):
        title = words("Cero entre cero, visto de cerca", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        zoom = m.ValueTracker(0)

        def reach():
            return 10 ** -zoom.get_value()

        def at(x, y):
            return [MIDDLE + WIDE * x / reach(), GROUND + TALL * y / reach(), 0]

        def road(rule, low, high, color):
            return m.VMobject(color=color, stroke_width=6).set_points_as_corners([at(low + (high - low) * k / 80, rule(low + (high - low) * k / 80)) for k in range(81)]).set_z_index(2)

        axes = m.VGroup(m.Line([MIDDLE - WIDE, GROUND, 0], [MIDDLE + WIDE, GROUND, 0], color=MUTED, stroke_width=2), m.Line([MIDDLE, GROUND - 1.5, 0], [MIDDLE, GROUND + 3.7, 0], color=MUTED, stroke_width=2))
        top = m.always_redraw(lambda: road(f, max(-reach(), math.log(1 - 1.3 * reach()) / 2) if reach() < 0.7 else -reach(), math.log(1 + 2.2 * reach()) / 2, BLUE))
        low = m.always_redraw(lambda: road(math.sin, -reach(), reach(), GREEN))
        names = m.VGroup(m.always_redraw(lambda: tex("f", size=42, color=BLUE).move_to([at(math.log(1 + 2.2 * reach()) / 2, 0)[0] - 0.35, GROUND + 3.5, 0])), tex("g", size=42, color=GREEN).move_to([MIDDLE + WIDE + 0.3, GROUND + 1.5, 0]))
        ask = tex(r"\lim_{x \to 0}", r"\frac{e^{2x} - 1}{\sin x}", size=50).move_to([3.8, 1.9, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(ask))
        self.play(m.FadeIn(top), m.FadeIn(low), m.FadeIn(names))
        zero = words("las dos valen 0 en $x = 0$: queda $0/0$", size=30, color=MUTED).move_to([3.8, 0.95, 0])
        self.play(m.FadeIn(zero))
        self.wait(0.8)

        def probe():
            return 0.5 * reach()

        sticks = m.always_redraw(lambda: m.VGroup(m.Line(at(probe(), 0), at(probe(), f(probe())), color=BLUE, stroke_width=5), m.Line(at(probe(), 0), at(probe(), math.sin(probe())), color=GREEN, stroke_width=9),
                                                  m.Dot(at(probe(), f(probe())), radius=0.09, color=INK), m.Dot(at(probe(), math.sin(probe())), radius=0.09, color=INK)).set_z_index(4))
        place = m.always_redraw(lambda: tex(f"x = {probe():.4f}", size=38, color=MUTED).move_to([2.3, 0.15, 0]))
        share = m.always_redraw(lambda: m.VGroup(tex(r"\frac{f(x)}{g(x)} =", size=38, color=AMBER), m.DecimalNumber(f(probe()) / math.sin(probe()), num_decimal_places=3, font_size=44, color=AMBER)).arrange(m.RIGHT, buff=0.2).move_to([5.0, 0.15, 0]))
        self.play(m.FadeIn(sticks), m.FadeIn(place), m.FadeIn(share))
        self.play(zoom.animate.set_value(1), run_time=2.6)
        self.play(zoom.animate.set_value(3), run_time=2.4)
        near = words("de cerca son dos rectas, con pendientes 2 y 1", size=28, color=MUTED).move_to([3.8, -0.7, 0])
        self.play(m.FadeIn(near))
        self.wait(0.6)
        rule = tex(r"\lim_{x \to 0} \frac{f}{g} = \lim_{x \to 0} \frac{f'}{g'}", r"= \lim_{x \to 0} \frac{2e^{2x}}{\cos x} = 2", size=38, color=AMBER).move_to([3.8, -1.6, 0])
        self.play(m.FadeIn(rule))
        self.wait(1)
        care = words("antes hay que comprobar que quede $0/0$ o $\\infty/\\infty$", size=28, color=MUTED).move_to([3.8, -2.8, 0])
        self.play(m.FadeIn(care))
        self.wait(1)
        end = words("Cuando las dos se anulan, deciden sus velocidades", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
