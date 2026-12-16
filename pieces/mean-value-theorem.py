import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

LEFT, LOW, WIDE, TALL = -6.0, -2.5, 2.35, 0.028
FIRST = 1 - 1 / math.sqrt(3)
SECOND = 1 + 1 / math.sqrt(3)


def at(t, s):
    return [LEFT + WIDE * t, LOW + TALL * s, 0]


def place(t):
    u = t / 2
    return 160 * (3 * u * u - 2 * u ** 3)


def speed(t):
    u = t / 2
    return 480 * u * (1 - u)


class Room(Piece):
    def construct(self):
        title = words("Un viaje de 160 km en dos horas", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(at(0, 0), at(2.2, 0), color=MUTED, stroke_width=2), m.Line(at(0, 0), at(0, 170), color=MUTED, stroke_width=2))
        for t in (1, 2):
            axes.add(tex(rf"{t}\,\mathrm{{h}}", size=28, color=MUTED).move_to(at(t, -11)))
        for s in (80, 160):
            axes.add(tex(str(s), size=28, color=MUTED).move_to(at(-0.15, s)))
        curve = m.VMobject(color=BLUE, stroke_width=6).set_points_as_corners([at(2 * k / 150, place(2 * k / 150)) for k in range(151)]).set_z_index(3)
        self.play(m.FadeIn(title), m.FadeIn(axes))
        self.play(m.Create(curve), run_time=1.6)
        chord = m.Line(at(0, 0), at(2, 160), color=AMBER, stroke_width=4)
        ends = m.VGroup(m.Dot(at(0, 0), radius=0.1, color=AMBER), m.Dot(at(2, 160), radius=0.1, color=AMBER)).set_z_index(5)
        average = tex(r"\frac{160 - 0}{2 - 0} = 80\ \mathrm{km/h}", size=44, color=AMBER).move_to([3.8, 1.8, 0])
        self.play(m.Create(chord), m.FadeIn(ends), m.FadeIn(average))
        usual = words("velocidad promedio", size=28, color=MUTED).move_to([3.8, 1.05, 0])
        self.play(m.FadeIn(usual))
        self.wait(0.4)
        t = m.ValueTracker(0.02)
        now = t.get_value

        def tint():
            return GREEN if abs(speed(now()) - 80) < 1 else INK

        def touch():
            slope = speed(now())
            reach = 0.42 / math.hypot(1, slope * TALL / WIDE)
            return m.Line(at(now() - reach, place(now()) - reach * slope), at(now() + reach, place(now()) + reach * slope), color=tint(), stroke_width=5).set_z_index(4)

        tangent = m.always_redraw(touch)
        car = m.always_redraw(lambda: m.Dot(at(now(), place(now())), radius=0.11, color=tint()).set_z_index(6))
        center = [3.8, -0.95, 0]
        dial = m.VGroup(m.Arc(radius=1.25, start_angle=math.pi, angle=-math.pi, arc_center=center, color=MUTED, stroke_width=4))
        for value in (0, 40, 80, 120):
            angle = math.pi * (1 - value / 120)
            x, y = math.cos(angle), math.sin(angle)
            dial.add(m.Line([center[0] + 1.12 * x, center[1] + 1.12 * y, 0], [center[0] + 1.25 * x, center[1] + 1.25 * y, 0], color=AMBER if value == 80 else MUTED, stroke_width=4),
                     tex(str(value), size=26, color=AMBER if value == 80 else MUTED).move_to([center[0] + 1.58 * x, center[1] + 1.5 * y, 0]))

        def hand():
            angle = math.pi * (1 - speed(now()) / 120)
            return m.Line(center, [center[0] + 1.0 * math.cos(angle), center[1] + 1.0 * math.sin(angle), 0], color=tint(), stroke_width=6)

        needle = m.always_redraw(hand)
        value = m.always_redraw(lambda: m.DecimalNumber(speed(now()), num_decimal_places=0, font_size=44, color=tint()).move_to([3.8, -1.35, 0]))
        self.play(m.FadeIn(dial), m.FadeIn(needle), m.FadeIn(value), m.FadeIn(tangent), m.FadeIn(car))
        for stop in (FIRST, SECOND):
            self.play(t.animate.set_value(stop), run_time=2.4, rate_func=m.linear)
            still = m.Line(tangent.get_start(), tangent.get_end(), color=GREEN, stroke_width=5).set_z_index(4)
            self.add(still, m.Dot(at(stop, place(stop)), radius=0.11, color=GREEN).set_z_index(6))
            self.wait(1)
        self.play(t.animate.set_value(1.99), run_time=1.6, rate_func=m.linear)
        self.play(m.FadeOut(tangent), m.FadeOut(car))
        rule = tex(r"f'(c) = \frac{f(b) - f(a)}{b - a}", size=46, color=GREEN).move_to([3.8, -2.5, 0])
        self.play(m.FadeIn(rule))
        self.wait(1)
        end = words("En algún instante el velocímetro marca exactamente el promedio", size=35).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
