import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

LEFT, LOW = -6.1, -1.9
WIDE, TALL = 1.65, 3.2


def at(x, y):
    return [LEFT + WIDE * x, LOW + TALL * y, 0]


def span(f, low=0, high=math.pi, steps=120):
    return [at(low + (high - low) * k / steps, f(low + (high - low) * k / steps)) for k in range(steps + 1)]


def line(f, color, width=5):
    return m.VMobject(color=color, stroke_width=width).set_points_as_corners(span(f)).set_z_index(4)


def region(f, g, color, opacity=0.55, low=0, high=math.pi):
    return m.Polygon(*span(f, low, high), *reversed(span(g, low, high)), color=color, fill_color=color, fill_opacity=opacity, stroke_width=0)


class Room(Piece):
    def construct(self):
        title = words("Dos curvas que llenan un rectángulo", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(at(0, 0), at(math.pi + 0.15, 0), color=MUTED, stroke_width=2), m.Line(at(0, 0), at(0, 1.15), color=MUTED, stroke_width=2),
                        tex("0", size=32, color=MUTED).move_to(at(0, -0.11)), tex(r"\pi", size=32, color=MUTED).move_to(at(math.pi, -0.11)),
                        tex("1", size=32, color=MUTED).move_to(at(-0.15, 1)))
        box = m.Polygon(at(0, 0), at(math.pi, 0), at(math.pi, 1), at(0, 1), color=MUTED, stroke_width=3)
        square = lambda x: math.sin(x) ** 2
        curve = line(square, AMBER)
        below = region(square, lambda x: 0, AMBER)
        above = region(lambda x: 1, square, BLUE)
        one = tex(r"\sin^2 x", "+", r"\cos^2 x", "= 1", size=48).move_to([3.8, 2.1, 0])
        one[0].set_color(AMBER)
        one[2].set_color(BLUE)
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(box))
        self.play(m.Create(curve), m.FadeIn(one[0]), run_time=1.4)
        self.play(m.FadeIn(below))
        self.play(m.FadeIn(above), m.FadeIn(one[1:]))
        same = words("las dos partes tienen la misma área", size=30, color=MUTED).move_to([3.8, 1.35, 0])
        self.play(m.FadeIn(same))
        middle = m.DashedLine(at(0, 0.5), at(math.pi, 0.5), color=INK, stroke_width=3).set_z_index(5)
        double = tex(r"\sin^2 x = \frac{1 - \cos 2x}{2}", size=44).move_to([3.8, 0.4, 0])
        self.play(m.FadeIn(middle), m.FadeIn(double))
        self.wait(0.6)
        level = m.ValueTracker(1)

        def settling():
            s = level.get_value()
            return region(lambda x: 0.5 - 0.5 * s * math.cos(2 * x), lambda x: 0, AMBER)

        def rim():
            s = level.get_value()
            return line(lambda x: 0.5 - 0.5 * s * math.cos(2 * x), AMBER)

        pool, edge = m.always_redraw(settling), m.always_redraw(rim)
        self.remove(below, curve)
        self.add(pool, edge)
        self.play(m.FadeOut(above), run_time=0.5)
        self.play(level.animate.set_value(0), run_time=2.2)
        half = tex(r"\int_0^\pi \sin^2 x\, dx = \frac{\pi}{2}", size=44, color=AMBER).move_to([3.8, -0.8, 0])
        self.play(m.FadeIn(half))
        self.wait(0.8)

        second = words("Con una potencia impar, un factor se guarda", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        cube = lambda x: math.sin(x) ** 3
        hill, rind = region(cube, lambda x: 0, GREEN), line(cube, GREEN)
        self.play(*[m.FadeOut(part) for part in (title, pool, edge, middle, one, same, double)], m.FadeIn(second), half.animate.move_to([3.8, 2.0, 0]))
        split = tex(r"\sin^3 x\, dx", "= (1 - \\cos^2 x)", r"\sin x\, dx", size=42).move_to([3.8, 0.7, 0])
        split[0].set_color(GREEN)
        split[2].set_color(RED)
        self.play(m.Create(rind), m.FadeIn(hill), m.FadeIn(split[0]))
        self.play(m.FadeIn(split[1:]))
        swap = tex(r"u = \cos x, \quad", r"du = -\sin x\, dx", size=40).move_to([3.8, -0.2, 0])
        swap[1].set_color(RED)
        self.play(m.FadeIn(swap))
        done = tex(r"\int_0^\pi \sin^3 x\, dx = \int_{-1}^{1} (1 - u^2)\, du = \frac{4}{3}", size=38, color=GREEN).move_to([3.8, -1.5, 0])
        self.play(m.FadeIn(done))
        self.wait(1)
        end = words("Potencia par: ángulo doble. Potencia impar: sustitución", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(second), m.FadeIn(end))
        self.wait(3)
