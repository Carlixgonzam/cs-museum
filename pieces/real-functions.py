import math
import manimgx as m
from style import Piece, Plane, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-3.5, -0.5), unit=1.2)
        at = plane.at
        title = words("Una entrada, una sola salida", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(at(-2.5, 0), at(2.5, 0), color=MUTED, stroke_width=2), m.Line(at(0, -2.2), at(0, 2.4), color=MUTED, stroke_width=2))
        for value in (-2, 2):
            axes.add(tex(str(value), size=28, color=MUTED).move_to(at(value * 1.11, -0.25)))
        rule = tex(r"f(x) = \sqrt{4 - x^2}", size=48, color=BLUE).move_to([3.8, 1.9, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(rule))
        x = m.ValueTracker(-2)
        now = x.get_value

        def f(value):
            return math.sqrt(max(4 - value * value, 0))

        def walked():
            stop = max(now(), -1.999)
            return m.Arc(radius=2.4, start_angle=math.pi, angle=-(math.pi - math.acos(min(stop / 2, 1))), arc_center=at(0, 0), color=BLUE, stroke_width=6).set_z_index(3)

        path = m.always_redraw(walked)
        up = m.always_redraw(lambda: m.Line(at(now(), 0), at(now(), f(now())), color=GREEN, stroke_width=4))
        across = m.always_redraw(lambda: m.Line(at(now(), f(now())), at(0, f(now())), color=AMBER, stroke_width=4))
        dots = [m.always_redraw(lambda: m.Dot(at(now(), 0), radius=0.1, color=GREEN).set_z_index(6)), m.always_redraw(lambda: m.Dot(at(0, f(now())), radius=0.1, color=AMBER).set_z_index(6)),
                m.always_redraw(lambda: m.Dot(at(now(), f(now())), radius=0.1, color=INK).set_z_index(6))]
        first = m.always_redraw(lambda: m.DecimalNumber(now(), num_decimal_places=2, font_size=46, color=GREEN).move_to([2.6, 0.85, 0]))
        second = m.always_redraw(lambda: m.DecimalNumber(f(now()), num_decimal_places=2, font_size=46, color=AMBER).move_to([5.0, 0.85, 0]))
        goes = tex(r"\longmapsto", size=46, color=MUTED).move_to([3.8, 0.85, 0])
        self.play(*[m.FadeIn(part) for part in (path, up, across, *dots, first, second, goes)])
        self.play(x.animate.set_value(2), run_time=5, rate_func=m.linear)
        domain = m.Line(at(-2, 0), at(2, 0), color=GREEN, stroke_width=9).set_z_index(4)
        image = m.Line(at(0, 0), at(0, 2), color=AMBER, stroke_width=9).set_z_index(4)
        where = words("dominio: $[-2, 2]$", size=32, color=GREEN).move_to([3.8, 0.0, 0])
        reach = words("rango: $[0, 2]$", size=32, color=AMBER).move_to([3.8, -0.55, 0])
        self.play(m.FadeOut(across), m.FadeOut(up), m.Create(domain), m.FadeIn(where))
        self.play(m.Create(image), m.FadeIn(reach))
        self.wait(0.8)
        self.play(*[m.FadeOut(part) for part in (*dots, domain, image)], run_time=0.5)
        low = m.Arc(radius=2.4, start_angle=math.pi, angle=math.pi, arc_center=at(0, 0), color=RED, stroke_width=6).set_z_index(3)
        ring = tex("x^2 + y^2 = 4", size=46, color=RED).move_to([3.8, -1.5, 0])
        self.play(m.Create(low), m.FadeIn(ring), run_time=1.2)
        cut = m.ValueTracker(-2.3)
        here = cut.get_value
        blade = m.always_redraw(lambda: m.DashedLine(at(here(), -2.3), at(here(), 2.3), color=INK, stroke_width=3))
        hits = m.always_redraw(lambda: m.VGroup(*[m.Dot(at(here(), s * f(here())), radius=0.11, color=INK) for s in (-1, 1) if abs(here()) <= 2]).set_z_index(6))
        self.play(m.FadeIn(blade), m.FadeIn(hits), run_time=0.4)
        twice = words("una vertical la corta dos veces: no es función", size=28, color=MUTED).move_to([3.8, -2.2, 0])
        self.play(cut.animate.set_value(1.2), run_time=2.6)
        self.play(m.FadeIn(twice))
        self.wait(1)
        end = words("Una curva es función si cada vertical la corta a lo más una vez", size=35).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
