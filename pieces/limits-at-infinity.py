import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

LEFT, LOW, WIDE, TALL = -6.2, -2.5, 5.5, 1.45


def f(x):
    return (2 * x * x + 3 * x) / (x * x + 1)


class Room(Piece):
    def construct(self):
        title = words("Alejarse hasta que la curva parezca una recta", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line([LEFT, LOW, 0], [LEFT + WIDE + 0.2, LOW, 0], color=MUTED, stroke_width=2), m.Line([LEFT, LOW, 0], [LEFT, LOW + 3.2 * TALL, 0], color=MUTED, stroke_width=2))
        reach = m.ValueTracker(math.log10(5))

        def span():
            return 10 ** reach.get_value()

        def at(x, y):
            return [LEFT + WIDE * x / span(), LOW + TALL * y, 0]

        def road():
            marks = [span() * (k / 400) ** 2 for k in range(401)]
            return m.VMobject(color=BLUE, stroke_width=6).set_points_as_corners([at(x, f(x)) for x in marks]).set_z_index(3)

        def ruler():
            group = m.VGroup()
            for power in range(0, 5):
                for step in (1, 2, 5):
                    value = step * 10 ** power
                    share = value / span()
                    if 0.18 <= share <= 1.0:
                        fade = min(1, (share - 0.18) / 0.02)
                        x = at(value, 0)[0]
                        group.add(m.Line([x, LOW - 0.07, 0], [x, LOW + 0.07, 0], color=MUTED, stroke_width=2), tex(str(value), size=26, color=MUTED).set_opacity(fade).move_to([x, LOW - 0.32, 0]))
            return group

        curve, marks = m.always_redraw(road), m.always_redraw(ruler)
        rule = tex(r"f(x) = \frac{2x^2 + 3x}{x^2 + 1}", size=46, color=BLUE).move_to([3.8, 1.8, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(marks), m.FadeIn(rule))
        self.play(m.FadeIn(curve))
        goal = m.DashedLine([LEFT, LOW + 2 * TALL, 0], [LEFT + WIDE + 0.2, LOW + 2 * TALL, 0], color=GREEN, stroke_width=3)
        two = tex("2", size=32, color=GREEN).move_to([LEFT - 0.28, LOW + 2 * TALL, 0])
        self.wait(0.6)
        share = words("dividir todo entre la potencia más alta", size=28, color=MUTED).move_to([3.8, 0.8, 0])
        split = tex(r"\frac{2 + \frac{3}{x}}{1 + \frac{1}{x^2}}", size=50).move_to([3.8, -0.25, 0])
        self.play(m.FadeIn(share))
        self.play(m.FadeIn(split))
        self.wait(0.5)
        heads = m.VGroup(tex("x", size=38, color=MUTED).move_to([2.6, -1.3, 0]), tex("f(x)", size=38, color=MUTED).move_to([4.9, -1.3, 0]))
        far = m.always_redraw(lambda: tex(str(round(span())), size=44).move_to([2.6, -1.85, 0]))
        value = m.always_redraw(lambda: m.DecimalNumber(f(span()), num_decimal_places=4, font_size=44, color=BLUE).move_to([4.9, -1.85, 0]))
        tip = m.always_redraw(lambda: m.Dot(at(span(), f(span())), radius=0.1, color=INK).set_z_index(5))
        self.play(m.FadeIn(heads), m.FadeIn(far), m.FadeIn(value), m.FadeIn(tip), m.Create(goal), m.FadeIn(two))
        self.wait(0.4)
        for power in (1.6, 2.6, 4):
            self.play(reach.animate.set_value(power), run_time=2.2, rate_func=m.linear)
            self.wait(0.3)
        answer = tex(r"\lim_{x \to \infty} f(x) = \frac{2}{1} = 2", size=46, color=GREEN).move_to([3.8, -2.9, 0])
        self.play(m.FadeIn(answer))
        self.wait(1.2)
        end = words("La recta $y = 2$ es una asíntota horizontal", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
