import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

LEFT, LOW, UNIT = -6.0, -2.7, 1.0


class Room(Piece):
    def construct(self):
        title = words("Un rectángulo que crece por dos lados", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        h = m.ValueTracker(1)
        step = h.get_value
        f, g, up, over = 3.4, 2.7, 1.1, 1.4

        def block(x, y, wide, tall, color, opacity):
            return m.Polygon([LEFT + x, LOW + y, 0], [LEFT + x + wide, LOW + y, 0], [LEFT + x + wide, LOW + y + tall, 0], [LEFT + x, LOW + y + tall, 0], color=color, fill_color=color,
                             fill_opacity=opacity, stroke_width=2)

        base = block(0, 0, f, g, BLUE, 0.45)
        names = m.VGroup(tex("f", size=44, color=INK).move_to([LEFT + f / 2, LOW - 0.35, 0]), tex("g", size=44, color=INK).move_to([LEFT - 0.35, LOW + g / 2, 0]), tex("f g", size=56).move_to([LEFT + f / 2, LOW + g / 2, 0]))
        self.play(m.FadeIn(title), m.FadeIn(base), m.FadeIn(names))
        side = m.always_redraw(lambda: block(f, 0, over * step(), g, GREEN, 0.6))
        top = m.always_redraw(lambda: block(0, g, f, up * step(), AMBER, 0.6))
        corner = m.always_redraw(lambda: block(f, g, over * step(), up * step(), RED, 0.6))
        self.play(m.FadeIn(side), m.FadeIn(top), m.FadeIn(corner))
        gain = tex(r"\Delta(fg) =", r"g\,\Delta f", "+", r"f\,\Delta g", "+", r"\Delta f\,\Delta g", size=42).move_to([3.8, 1.9, 0])
        gain[1].set_color(GREEN)
        gain[3].set_color(AMBER)
        gain[5].set_color(RED)
        self.play(m.FadeIn(gain))
        self.wait(0.6)
        part = words("parte del aumento que es la esquina", size=28, color=RED).move_to([3.8, 1.1, 0])

        def portion():
            a, b = over * step(), up * step()
            return 100 * a * b / (a * g + b * f + a * b)

        value = m.always_redraw(lambda: m.VGroup(m.DecimalNumber(portion(), num_decimal_places=1, font_size=50, color=RED), tex(r"\%", size=44, color=RED)).arrange(m.RIGHT, buff=0.12).move_to([3.8, 0.45, 0]))
        self.play(m.FadeIn(part), m.FadeIn(value))
        self.wait(0.5)
        self.play(h.animate.set_value(0.3), run_time=2)
        self.play(h.animate.set_value(0.04), run_time=2)
        self.wait(0.4)
        rule = tex("(fg)' =", "f' g", "+", "f g'", size=52).move_to([3.8, -0.5, 0])
        rule[1].set_color(GREEN)
        rule[3].set_color(AMBER)
        self.play(m.FadeIn(rule))
        self.play(h.animate.set_value(0.6), run_time=1)
        self.wait(0.6)
        turn = words("el cociente sale de ahí: si $q = \\frac{f}{g}$, entonces $f = q g$", size=26, color=MUTED).move_to([3.8, -1.35, 0])
        self.play(m.FadeIn(turn))
        chain = tex("f' = q' g + q g'", size=42).move_to([3.8, -2.0, 0])
        self.play(m.FadeIn(chain))
        self.wait(0.4)
        last = tex(r"\left(\frac{f}{g}\right)' = \frac{f' g - f g'}{g^2}", size=42, color=BLUE).move_to([3.8, -2.98, 0])
        self.play(m.FadeIn(last))
        self.wait(1.2)
        end = words("Primero cambia uno, después el otro, y se suman los dos aportes", size=34).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
