import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

MIDDLE, HIGH, SCALE = -3.5, 1.25, 2.3
LEFT, LOW, WIDE, TALL = -6.0, -3.0, 2.5, 3.4
BEST = 2 / math.sqrt(3)


def wide(length):
    return math.sqrt(max(1 - length ** 2 / 4, 0))


def volume(length):
    return math.pi / 4 * wide(length) ** 2 * length


def at(x, y):
    return [LEFT + WIDE * x, LOW + TALL * y, 0]


class Room(Piece):
    def construct(self):
        title = words("El barril de Kepler", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        length = m.ValueTracker(0.35)
        now = length.get_value

        def barrel():
            half, tall = SCALE * now() / 2, SCALE * wide(now()) / 2
            depth = 0.16 * tall + 0.05
            body = m.Polygon([MIDDLE - half, HIGH - tall, 0], [MIDDLE + half, HIGH - tall, 0], [MIDDLE + half, HIGH + tall, 0], [MIDDLE - half, HIGH + tall, 0],
                             color=ORANGE, fill_color=ORANGE, fill_opacity=0.22, stroke_width=0)
            sides = [m.Line([MIDDLE - half, HIGH + s * tall, 0], [MIDDLE + half, HIGH + s * tall, 0], color=ORANGE, stroke_width=4) for s in (-1, 1)]
            caps = [m.Ellipse(width=2 * depth, height=2 * tall, color=ORANGE, fill_color=ORANGE, fill_opacity=0.22, stroke_width=4).move_to([MIDDLE + s * half, HIGH, 0]) for s in (-1, 1)]
            return m.VGroup(body, *sides, *caps)

        def stick():
            half, tall = SCALE * now() / 2, SCALE * wide(now()) / 2
            return m.Line([MIDDLE, HIGH + tall, 0], [MIDDLE + half, HIGH - tall, 0], color=AMBER, stroke_width=7).set_z_index(5)

        cask, rod = m.always_redraw(barrel), m.always_redraw(stick)
        tale = words("el precio dependía solo de la vara", size=28, color=AMBER).move_to([3.8, 2.25, 0])
        ask = words("con la misma vara, ¿qué barril trae más vino?", size=28, color=MUTED).move_to([3.8, 1.8, 0])
        self.play(m.FadeIn(title), m.FadeIn(cask), m.FadeIn(rod))
        self.play(m.FadeIn(tale))
        self.play(length.animate.set_value(1.7), run_time=2)
        self.play(m.FadeIn(ask), length.animate.set_value(0.35), run_time=1.6)
        tie = tex(r"d^2 + \left(\frac{L}{2}\right)^2 = 1", size=40, color=AMBER).move_to([3.8, 0.95, 0])
        self.play(m.FadeIn(tie))
        amount = tex(r"V = \frac{\pi}{4}\, d^2 L = \frac{\pi}{4}\left(L - \frac{L^3}{4}\right)", size=40, color=BLUE).move_to([3.8, -0.25, 0])
        self.play(m.FadeIn(amount))
        axes = m.VGroup(m.Line(at(0, 0), at(2.1, 0), color=MUTED, stroke_width=2), m.Line(at(0, 0), at(0, 0.72), color=MUTED, stroke_width=2),
                        tex("L", size=32, color=MUTED).move_to(at(2.2, 0)), tex("V", size=32, color=BLUE).move_to(at(-0.12, 0.66)))
        trail = m.always_redraw(lambda: m.VMobject(color=BLUE, stroke_width=5).set_points_as_corners([at(now() * k / 120, volume(now() * k / 120)) for k in range(121)]))
        dot = m.always_redraw(lambda: m.Dot(at(now(), volume(now())), radius=0.1, color=INK).set_z_index(5))
        self.play(m.FadeIn(axes), m.FadeIn(trail), m.FadeIn(dot))
        self.play(length.animate.set_value(1.9), run_time=4, rate_func=m.linear)
        whole = m.VMobject(color=BLUE, stroke_width=5).set_points_as_corners([at(2 * k / 160, volume(2 * k / 160)) for k in range(161)])
        self.add(whole)
        self.remove(trail)
        zero = tex(r"V' = \frac{\pi}{4}\left(1 - \frac{3L^2}{4}\right) = 0", size=40, color=GREEN).move_to([3.8, -1.55, 0])
        self.play(m.FadeIn(zero), length.animate.set_value(BEST), run_time=1.6)
        flat = m.Line(at(BEST - 0.4, volume(BEST)), at(BEST + 0.4, volume(BEST)), color=GREEN, stroke_width=5)
        drop = m.DashedLine(at(BEST, 0), at(BEST, volume(BEST)), color=GREEN, stroke_width=2)
        best = tex(r"L = \frac{2}{\sqrt{3}} \approx 1.155, \quad \frac{L}{d} = \sqrt{2}", size=40, color=GREEN).move_to([3.8, -2.8, 0])
        self.play(m.FadeIn(flat), m.FadeIn(drop), m.FadeIn(best))
        self.wait(1.4)
        end = words("En el mejor barril la derivada es cero", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
