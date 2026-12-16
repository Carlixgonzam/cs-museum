import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

LEFT, LOW, SIZE = -5.9, -2.7, 4.7


def at(x, y):
    return [LEFT + SIZE * x, LOW + SIZE * y, 0]


class Room(Piece):
    def construct(self):
        title = words("La raíz es el lado de un triángulo", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(at(0, 0), at(1.1, 0), color=MUTED, stroke_width=2), m.Line(at(0, 0), at(0, 1.08), color=MUTED, stroke_width=2))
        arc = m.Arc(radius=SIZE, start_angle=0, angle=math.pi / 2, arc_center=at(0, 0), color=INK, stroke_width=5)
        curve = tex(r"y = \sqrt{1 - x^2}", size=48).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(curve))
        self.play(m.Create(arc), run_time=1.2)
        turn = m.ValueTracker(0.62)

        def tip():
            return math.sin(turn.get_value()), math.cos(turn.get_value())

        def side(start, end, color, width=6):
            return m.always_redraw(lambda: m.Line(at(*start()), at(*end()), color=color, stroke_width=width).set_z_index(4))

        long = side(lambda: (0, 0), tip, AMBER)
        foot = side(lambda: (0, 0), lambda: (tip()[0], 0), BLUE)
        wall = side(lambda: (tip()[0], 0), tip, RED)
        dot = m.always_redraw(lambda: m.Dot(at(*tip()), radius=0.11, color=AMBER).set_z_index(6))
        wedge = m.always_redraw(lambda: m.Arc(radius=0.75, start_angle=math.pi / 2 - turn.get_value(), angle=turn.get_value(), arc_center=at(0, 0), color=INK, stroke_width=3).set_z_index(4))
        names = m.VGroup(
            m.always_redraw(lambda: tex("1", size=36, color=AMBER).move_to(at(tip()[0] / 2 + 0.05, tip()[1] / 2 - 0.04))),
            m.always_redraw(lambda: tex("x", size=36, color=BLUE).move_to(at(tip()[0] / 2, -0.07))),
            m.always_redraw(lambda: tex(r"\theta", size=36).move_to(at(0.22 * math.sin(turn.get_value() / 2), 0.22 * math.cos(turn.get_value() / 2)))),
        )
        self.play(*[m.FadeIn(part) for part in (long, foot, wall, dot, wedge, names)])
        rule = tex("x = \\sin\\theta", size=44, color=BLUE).move_to([3.8, 1.2, 0])
        root = tex(r"\sqrt{1 - x^2} = \cos\theta", size=44, color=RED).move_to([3.8, 0.5, 0])
        self.play(m.FadeIn(rule))
        self.play(m.FadeIn(root))
        self.play(turn.animate.set_value(1.0), run_time=1.6)
        self.play(turn.animate.set_value(0.45), run_time=1.6)

        def slice_of_pie():
            a = turn.get_value()
            rim = [at(math.sin(a * k / 40), math.cos(a * k / 40)) for k in range(41)]
            return m.Polygon(at(0, 0), *rim, color=AMBER, fill_color=AMBER, fill_opacity=0.45, stroke_width=0)

        def corner():
            x, y = tip()
            return m.Polygon(at(0, 0), at(x, 0), at(x, y), color=GREEN, fill_color=GREEN, fill_opacity=0.45, stroke_width=0)

        pie, wing = m.always_redraw(slice_of_pie), m.always_redraw(corner)
        area = tex(r"\int_0^x \sqrt{1 - t^2}\, dt =", r"\frac{\theta}{2}", "+", r"\frac{\sin\theta\cos\theta}{2}", size=40).move_to([3.8, -0.7, 0])
        area[1].set_color(AMBER)
        area[3].set_color(GREEN)
        self.play(m.FadeIn(pie), m.FadeIn(area[0]), m.FadeIn(area[1]))
        self.play(m.FadeIn(wing), m.FadeIn(area[2]), m.FadeIn(area[3]))
        number = m.always_redraw(lambda: m.DecimalNumber((turn.get_value() + math.sin(turn.get_value()) * math.cos(turn.get_value())) / 2,
                                                         num_decimal_places=4, font_size=54).move_to([3.8, -1.75, 0]))
        self.play(m.FadeIn(number))
        self.play(turn.animate.set_value(math.pi / 2 - 0.0005), m.FadeOut(names), run_time=3.4)
        whole = tex(r"\int_0^1 \sqrt{1 - x^2}\, dx = \frac{\pi}{4}", size=44).move_to([3.8, -2.8, 0])
        self.play(m.FadeIn(whole))
        self.wait(0.8)
        end = words("Al cambiar $x$ por un ángulo, la raíz desaparece", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
