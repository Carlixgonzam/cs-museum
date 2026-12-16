import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

LEFT, LOW, WIDE, TALL = -4.7, -2.7, 1.35, 0.62


def at(x, y):
    return [LEFT + WIDE * x, LOW + TALL * y, 0]


def road(base, color, width=6):
    marks = [-1.3 + 4.3 * k / 200 for k in range(201)]
    return m.VMobject(color=color, stroke_width=width).set_points_as_corners([at(x, base ** x) for x in marks if base ** x <= 8.3])


class Room(Piece):
    def construct(self):
        title = words("Crecer siempre en la misma proporción", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(at(-1.4, 0), at(3.4, 0), color=MUTED, stroke_width=2), m.Line(at(0, 0), at(0, 8.4), color=MUTED, stroke_width=2))
        for value in (-1, 1, 2, 3):
            axes.add(tex(str(value), size=28, color=MUTED).move_to(at(value, -0.5)))
        rule = tex("y = 2^x", size=50, color=BLUE).move_to([3.8, 2.0, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(rule))
        stems, tags = m.VGroup(), m.VGroup()
        for x in (-1, 0, 1, 2, 3):
            stem = m.Line(at(x, 0), at(x, 2 ** x), color=GREEN, stroke_width=12)
            tag = tex(r"\tfrac{1}{2}" if x < 0 else str(2 ** x), size=32, color=GREEN).move_to(at(x - 0.24, 2 ** x + (0.65 if x < 0 else 0.25)))
            self.play(m.GrowFromPoint(stem, at(x, 0)), m.FadeIn(tag), run_time=0.45)
            stems.add(stem)
            tags.add(tag)
        step = words("un paso a la derecha: el doble", size=30, color=GREEN).move_to([3.8, 1.25, 0])
        curve = road(2, BLUE).set_z_index(3)
        self.play(m.FadeIn(step))
        self.play(m.Create(curve), run_time=1.3)
        self.wait(0.6)
        base = m.ValueTracker(2)
        now = base.get_value
        live = m.always_redraw(lambda: road(now(), BLUE).set_z_index(3))

        def lean():
            slope = math.log(now())
            return m.Line(at(-1.1, 1 - 1.1 * slope), at(1.7, 1 + 1.7 * slope), color=AMBER, stroke_width=5).set_z_index(4)

        tangent = m.always_redraw(lean)
        dot = m.Dot(at(0, 1), radius=0.11, color=INK).set_z_index(6)
        ask = words("¿con qué pendiente cruza el eje $y$?", size=30, color=AMBER).move_to([3.8, 1.0, 0])
        self.add(live)
        self.remove(curve)
        other = tex("y = b^x", size=50, color=BLUE).move_to([3.8, 2.0, 0])
        self.play(m.FadeOut(rule, run_time=0.3), m.FadeIn(other), m.FadeOut(step), m.FadeOut(stems), m.FadeOut(tags), m.FadeIn(tangent), m.FadeIn(dot), m.FadeIn(ask))
        heads = m.VGroup(words("base", size=30, color=BLUE).move_to([2.5, 0.1, 0]), words("pendiente", size=30, color=AMBER).move_to([5.0, 0.1, 0]))
        left = m.always_redraw(lambda: m.DecimalNumber(now(), num_decimal_places=3, font_size=50, color=BLUE).move_to([2.5, -0.5, 0]))
        right = m.always_redraw(lambda: m.DecimalNumber(math.log(now()), num_decimal_places=3, font_size=50, color=AMBER).move_to([5.0, -0.5, 0]))
        self.play(m.FadeIn(heads), m.FadeIn(left), m.FadeIn(right))
        self.wait(0.6)
        self.play(base.animate.set_value(3), run_time=2.2)
        self.wait(0.5)
        self.play(base.animate.set_value(math.e), run_time=1.6)
        answer = tex(r"e \approx 2.71828", size=50, color=GREEN).move_to([3.8, -1.6, 0])
        why = words("la única base con pendiente 1 en ese punto", size=28, color=MUTED).move_to([3.8, -2.3, 0])
        self.play(m.FadeIn(answer), m.FadeIn(why))
        self.wait(1.2)
        end = words("Por eso $e^x$ es la exponencial natural del cálculo", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
