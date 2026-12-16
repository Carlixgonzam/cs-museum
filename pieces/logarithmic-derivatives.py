import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK


def power(x):
    return math.exp(x * math.log(x)) if x > 0 else 1


class Room(Piece):
    def construct(self):
        title = words("Tomar logaritmos antes de derivar", size=36, color=MUTED).to_edge(m.UP, buff=0.5)

        def at(x, y):
            return [-6.3 + 1.2 * x, -0.6 + 1.2 * y, 0]

        axes = m.VGroup(m.Line(at(-0.2, 0), at(4.8, 0), color=MUTED, stroke_width=2), m.Line(at(0, -2.1), at(0, 2.2), color=MUTED, stroke_width=2))
        for value in (1, 2, 3, 4):
            axes.add(m.Line([at(value, 0)[0], at(0, 0)[1] - 0.07, 0], [at(value, 0)[0], at(0, 0)[1] + 0.07, 0], color=MUTED, stroke_width=2), tex(str(value), size=26, color=MUTED).move_to([at(value, 0)[0], at(0, 0)[1] - 0.32, 0]))
        curve = m.VMobject(color=BLUE, stroke_width=6).set_points_as_corners([at(math.exp(v), v) for v in [-2 + 3.54 * k / 140 for k in range(141)]]).set_z_index(2)
        rule = tex(r"(\ln x)' = \frac{1}{x}", size=50, color=AMBER).move_to([3.8, 1.8, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes), m.Create(curve), run_time=1.2)
        x = m.ValueTracker(0.5)
        now = x.get_value

        def lean():
            s = 1 / now()
            reach = 0.95 / math.hypot(1, s)
            return m.Line(at(now() - reach, math.log(now()) - reach * s), at(now() + reach, math.log(now()) + reach * s), color=AMBER, stroke_width=6).set_z_index(4)

        tangent = m.always_redraw(lean)
        dot = m.always_redraw(lambda: m.Dot(at(now(), math.log(now())), radius=0.1, color=INK).set_z_index(6))
        read = m.always_redraw(lambda: m.VGroup(tex(f"x = {now():.2f}", size=42), tex(f"\\text{{pendiente }} {1 / now():.2f}", size=42, color=AMBER)).arrange(m.RIGHT, buff=0.6).move_to([3.8, 0.75, 0]))
        self.play(m.FadeIn(tangent), m.FadeIn(dot), m.FadeIn(read), m.FadeIn(rule))
        self.play(x.animate.set_value(4), run_time=3.6)
        slow = words("sube cada vez más despacio, pero no para", size=28, color=MUTED).move_to([3.8, 0.1, 0])
        self.play(m.FadeIn(slow))
        self.wait(0.8)
        self.play(*[m.FadeOut(part) for part in (axes, curve, tangent, dot, read, slow)], m.FadeOut(rule), run_time=0.6)

        def put(u, v):
            return [-6.2 + 2.45 * u, -2.9 + 1.2 * v, 0]

        frame = m.VGroup(m.Line(put(-0.1, 0), put(2.15, 0), color=MUTED, stroke_width=2), m.Line(put(0, -0.1), put(0, 4.2), color=MUTED, stroke_width=2))
        for value in (1, 2):
            frame.add(tex(str(value), size=26, color=MUTED).move_to([put(value, 0)[0], put(0, 0)[1] - 0.3, 0]), m.Line([put(value, 0)[0], put(0, 0)[1] - 0.07, 0], [put(value, 0)[0], put(0, 0)[1] + 0.07, 0], color=MUTED, stroke_width=2))
        tower = m.VMobject(color=BLUE, stroke_width=6).set_points_as_corners([put(0.0005 + 2.0 * (k / 200) ** 2, power(0.0005 + 2.0 * (k / 200) ** 2)) for k in range(201)]).set_z_index(2)
        ask = tex("y = x^x", size=54, color=BLUE).move_to([3.8, 2.1, 0])
        none = words("ni potencia ni exponencial: $x$ está arriba y abajo", size=28, color=MUTED).move_to([3.8, 1.4, 0])
        self.play(m.FadeIn(frame), m.FadeIn(ask))
        self.play(m.Create(tower), m.FadeIn(none), run_time=1.4)
        one = tex(r"\ln y = x \ln x", size=46).move_to([3.8, 0.55, 0])
        two = tex(r"\frac{y'}{y} = \ln x + 1", size=46).move_to([3.8, -0.45, 0])
        three = tex(r"y' = x^x (\ln x + 1)", size=48, color=GREEN).move_to([3.8, -1.55, 0])
        for line in (one, two, three):
            self.play(m.FadeIn(line))
            self.wait(0.4)
        u = m.ValueTracker(1.5)
        here = u.get_value

        def rest():
            s = power(here()) * (math.log(here()) + 1) * 1.2 / 2.45
            reach = 1.1 / math.hypot(1, s)
            c = put(here(), power(here()))
            return m.Line([c[0] - reach, c[1] - reach * s, 0], [c[0] + reach, c[1] + reach * s, 0], color=GREEN, stroke_width=6).set_z_index(4)

        touch = m.always_redraw(rest)
        spot = m.always_redraw(lambda: m.Dot(put(here(), power(here())), radius=0.1, color=INK).set_z_index(6))
        self.play(m.FadeIn(touch), m.FadeIn(spot))
        self.play(u.animate.set_value(1 / math.e), run_time=2.6)
        lowest = tex(r"y' = 0 \ \text{ en } \ x = \frac{1}{e} \approx 0.368", size=42, color=AMBER).move_to([3.8, -2.75, 0])
        self.play(m.FadeIn(lowest))
        self.wait(1.2)
        end = words("El logaritmo baja el exponente y deja un producto fácil de derivar", size=34).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
