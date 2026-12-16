import math
import manimgx as m
from style import Piece, Plane, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-3.7, -0.5), unit=1.85)
        at = plane.at
        title = words("La velocidad de un punto que da vueltas", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        circle = m.Circle(radius=1.85, color=DIM, stroke_width=4).move_to(at(0, 0))
        axes = m.VGroup(m.Line(at(-1.25, 0), at(1.25, 0), color=MUTED, stroke_width=2), m.Line(at(0, -1.25), at(0, 1.25), color=MUTED, stroke_width=2))
        t = m.ValueTracker(0.5)
        now = t.get_value

        def spot():
            return math.cos(now()), math.sin(now())

        ray = m.always_redraw(lambda: m.Line(at(0, 0), at(*spot()), color=INK, stroke_width=4))
        dot = m.always_redraw(lambda: m.Dot(at(*spot()), radius=0.11, color=INK).set_z_index(6))
        tall = m.always_redraw(lambda: m.Line(at(spot()[0], 0), at(*spot()), color=BLUE, stroke_width=6))
        wide = m.always_redraw(lambda: m.Line(at(0, 0), at(spot()[0], 0), color=GREEN, stroke_width=6))
        place = tex(r"(\cos t,\ \sin t)", size=48).move_to([3.8, 1.9, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(circle), m.FadeIn(ray), m.FadeIn(wide), m.FadeIn(tall), m.FadeIn(dot), m.FadeIn(place))
        unit = words("recorre una unidad de arco por segundo", size=28, color=MUTED).move_to([3.8, 1.25, 0])
        self.play(m.FadeIn(unit))

        def pointer(a, b, color, width):
            start, stop = at(*a), at(*b)
            if math.dist(start, stop) < 0.08:
                return m.Dot(start, radius=0.02, color=color)
            return m.Arrow(start, stop, buff=0, color=color, stroke_width=width, tip_length=0.2, max_tip_length_to_length_ratio=0.3)

        fast = m.always_redraw(lambda: pointer(spot(), (spot()[0] - spot()[1], spot()[1] + spot()[0]), AMBER, 7).set_z_index(5))
        self.play(m.FadeIn(fast))
        self.play(t.animate.set_value(0.95), run_time=1.5)
        turned = words("la flecha es el radio girado un cuarto de vuelta", size=28, color=AMBER).move_to([3.8, 0.6, 0])
        self.play(m.FadeIn(turned))
        rise = m.always_redraw(lambda: pointer((spot()[0] - spot()[1], spot()[1]), (spot()[0] - spot()[1], spot()[1] + spot()[0]), GREEN, 6).set_z_index(4))
        back = m.always_redraw(lambda: pointer(spot(), (spot()[0] - spot()[1], spot()[1]), BLUE, 6).set_z_index(4))
        self.play(m.FadeIn(rise), m.FadeIn(back))
        first = tex(r"(\sin t)' = \cos t", size=48, color=GREEN).move_to([3.8, -0.3, 0])
        second = tex(r"(\cos t)' = -\sin t", size=48, color=BLUE).move_to([3.8, -1.05, 0])
        self.play(m.FadeIn(first))
        self.play(m.FadeIn(second))
        self.play(t.animate.set_value(0.95 + 2 * math.pi), run_time=6.5, rate_func=m.linear)
        self.wait(0.4)
        key = tex(r"\lim_{h \to 0} \frac{\sin h}{h} = 1", size=44).move_to([3.8, -2.1, 0])
        why = words("de cerca, el arco y la altura casi coinciden", size=28, color=MUTED).move_to([3.8, -2.95, 0])
        h = m.ValueTracker(1.1)
        self.play(*[m.FadeOut(part) for part in (fast, rise, back, ray, tall, wide, dot)], run_time=0.5)
        self.play(m.FadeOut(circle), m.FadeOut(axes), run_time=0.4)
        angle = h.get_value

        def near(turn):
            size = 2.9 / angle()
            return [-2.4 - size * (1 - math.cos(turn)), -2.0 + size * math.sin(turn), 0]

        def sweep(low, high, color, width):
            return m.VMobject(color=color, stroke_width=width).set_points_as_corners([near(low + (high - low) * k / 60) for k in range(61)])

        def spoke():
            top, size = near(angle()), min(2.9 / angle(), 4.2)
            return m.Line(top, [top[0] - size * math.cos(angle()), top[1] - size * math.sin(angle()), 0], color=INK, stroke_width=3)

        rim = m.always_redraw(lambda: sweep(0, 1.25 * angle(), DIM, 4))
        ground = m.always_redraw(lambda: m.Line([-2.4 - min(2.9 / angle(), 4.2), -2.0, 0], [-2.0, -2.0, 0], color=MUTED, stroke_width=3))
        radius = m.always_redraw(spoke)
        bend = m.always_redraw(lambda: sweep(0, angle(), AMBER, 9).set_z_index(4))
        drop = m.always_redraw(lambda: m.Line([near(angle())[0], -2.0, 0], near(angle()), color=BLUE, stroke_width=7).set_z_index(5))
        labels = m.VGroup(tex("h", size=44, color=AMBER).move_to([-1.75, -0.6, 0]), m.always_redraw(lambda: tex(r"\sin h", size=36, color=BLUE).move_to([near(angle())[0], -2.3, 0])))
        self.play(*[m.FadeIn(part) for part in (rim, ground, radius, labels)], run_time=0.4)
        value = m.always_redraw(lambda: m.VGroup(tex(r"\frac{\sin h}{h} =", size=40), m.DecimalNumber(math.sin(h.get_value()) / h.get_value(), num_decimal_places=4, font_size=42)
                                                 ).arrange(m.RIGHT, buff=0.2).move_to([-4.2, -3.1, 0]))
        self.play(m.FadeIn(bend), m.FadeIn(drop), m.FadeIn(value), m.FadeIn(key), m.FadeIn(why))
        self.play(h.animate.set_value(0.1), run_time=2.8)
        self.wait(1)
        end = words("Al derivar, el seno da el coseno, y el coseno da menos el seno", size=35).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
