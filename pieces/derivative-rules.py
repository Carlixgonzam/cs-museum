import math
import manimgx as m
from style import Piece, Space, tex, words, MUTED, DIM, DEEP, TEAL, BLUE, GREEN, AMBER, RED, INK


def box(low, high, colors):
    (a, b, c), (p, q, r) = low, high
    return [([(p, b, c), (p, q, c), (p, q, r), (p, b, r)], colors[0]), ([(a, q, c), (p, q, c), (p, q, r), (a, q, r)], colors[1]), ([(a, b, r), (p, b, r), (p, q, r), (a, q, r)], colors[2])]


class Room(Piece):
    def construct(self):
        title = words("Cuánto crece cuando el lado crece un poco", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        left, low, side, extra = -5.4, -2.6, 3.2, 0.5

        def block(x, y, wide, tall, color, opacity=0.6):
            return m.Polygon([x, y, 0], [x + wide, y, 0], [x + wide, y + tall, 0], [x, y + tall, 0], color=color, fill_color=color, fill_opacity=opacity, stroke_width=2)

        square = block(left, low, side, side, BLUE, 0.45)
        tag = tex("x^2", size=56, color=INK).move_to([left + side / 2, low + side / 2, 0])
        self.play(m.FadeIn(title), m.FadeIn(square), m.FadeIn(tag))
        right = block(left + side, low, extra, side, GREEN)
        above = block(left, low + side, side, extra, GREEN)
        corner = block(left + side, low + side, extra, extra, RED)
        names = m.VGroup(tex("x", size=40, color=GREEN).move_to([left + side + extra + 0.3, low + side / 2, 0]), tex("dx", size=36, color=GREEN).move_to([left + side + extra / 2, low - 0.3, 0]),
                         tex("x", size=40, color=GREEN).move_to([left + side / 2, low + side + extra + 0.3, 0]))
        self.play(m.FadeIn(right), m.FadeIn(above), m.FadeIn(names))
        gain = tex(r"d(x^2) =", r"2x\, dx", r"+\, (dx)^2", size=46).move_to([3.8, 1.9, 0])
        gain[1].set_color(GREEN)
        gain[2].set_color(RED)
        self.play(m.FadeIn(corner), m.FadeIn(gain))
        tiny = words("dos franjas; la esquina no cuenta", size=28, color=MUTED).move_to([3.8, 1.2, 0])
        self.play(m.FadeIn(tiny), corner.animate.set_opacity(0.15))
        self.wait(0.8)
        self.play(*[m.FadeOut(part) for part in (square, tag, right, above, corner, names)], run_time=0.5)

        space = Space(center=(-3.6, -1.35), unit=1.0, turn=45, tilt=24)
        s, d = 2.0, 0.3
        cube = space.solid(box((0, 0, 0), (s, s, s), ("#2a5caa", "#234c8c", "#3f7bd6")), opacity=1)
        away = m.ValueTracker(0.75)
        go = away.get_value
        shades = ("#3f9c74", "#358461", "#58c994")
        sheets = [m.always_redraw(lambda: space.stack(box((s + go(), 0, 0), (s + go() + d, s, s), shades), 1).set_z_index(3)),
                  m.always_redraw(lambda: space.stack(box((0, s + go(), 0), (s, s + go() + d, s), shades), 1).set_z_index(3)),
                  m.always_redraw(lambda: space.stack(box((0, 0, s + go()), (s, s, s + go() + d), shades), 1).set_z_index(3))]
        self.play(m.FadeIn(cube))
        self.play(*[m.FadeIn(sheet) for sheet in sheets])
        three = tex(r"d(x^3) \approx", r"3x^2\, dx", size=46).move_to([3.8, 0.35, 0])
        three[1].set_color(GREEN)
        plates = words("tres placas de área $x^2$", size=28, color=MUTED).move_to([3.8, -0.3, 0])
        self.play(m.FadeIn(three), m.FadeIn(plates), away.animate.set_value(0.02), run_time=1.6)
        rule = tex(r"\frac{d}{dx}\, x^n = n\, x^{n - 1}", size=42, color=GREEN).move_to([3.8, -1.15, 0])
        self.play(m.FadeIn(rule))
        self.wait(1.1)
        self.play(m.FadeOut(cube), *[m.FadeOut(sheet) for sheet in sheets], run_time=0.5)

        def at(x, y):
            return [-4.6 + 1.5 * x, -2.7 + 0.75 * y, 0]

        axes = m.VGroup(m.Line(at(-1.3, 0), at(2.2, 0), color=MUTED, stroke_width=2), m.Line(at(0, 0), at(0, 6.2), color=MUTED, stroke_width=2))
        curve = m.VMobject(color=BLUE, stroke_width=6).set_points_as_corners([at(x, math.exp(x)) for x in [-1.3 + 3.1 * k / 120 for k in range(121)]]).set_z_index(3)
        t = m.ValueTracker(-0.3)
        now = t.get_value

        def lean():
            h = math.exp(now())
            return m.Line(at(now() - 1, 0), at(now() + 0.45, 1.45 * h), color=AMBER, stroke_width=5).set_z_index(4)

        tangent = m.always_redraw(lean)
        stem = m.always_redraw(lambda: m.Line(at(now(), 0), at(now(), math.exp(now())), color=GREEN, stroke_width=6))
        foot = m.always_redraw(lambda: m.Line(at(now() - 1, 0), at(now(), 0), color=INK, stroke_width=6))
        one = m.always_redraw(lambda: tex("1", size=32).move_to([at(now() - 0.5, 0)[0], at(0, 0)[1] - 0.3, 0]))
        dot = m.always_redraw(lambda: m.Dot(at(now(), math.exp(now())), radius=0.1, color=INK).set_z_index(6))
        own = tex(r"\frac{d}{dx}\, e^x = e^x", size=42, color=AMBER).move_to([3.8, -2.3, 0])
        same = words("su altura es siempre su pendiente", size=28, color=MUTED).move_to([3.8, -3.1, 0])
        self.play(m.FadeIn(axes), m.Create(curve), m.FadeIn(own))
        self.play(*[m.FadeIn(part) for part in (tangent, stem, foot, one, dot)], m.FadeIn(same))
        self.play(t.animate.set_value(1.35), run_time=3.5)
        self.wait(0.8)
        end = words("Así se deriva cualquier polinomio, y $e^x$ se queda igual", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
