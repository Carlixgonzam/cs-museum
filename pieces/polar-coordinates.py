import math
import manimgx as m
from style import Piece, Plane, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-3.5, -0.45), unit=0.93)
        title = words("Una distancia y un ángulo", size=36, color=MUTED).to_edge(m.UP, buff=0.5)

        def polar(r, angle):
            return plane.at(r * math.cos(angle), r * math.sin(angle))

        web = m.VGroup(*[m.Circle(radius=0.93 * r, color=DIM, stroke_width=1.5).move_to(plane.at(0, 0)) for r in (1, 2, 3)],
                       *[m.Line(plane.at(0, 0), polar(3, k * math.pi / 6), color=DIM, stroke_width=1.5) for k in range(12)])
        axis = m.Line(plane.at(0, 0), polar(3.2, 0), color=MUTED, stroke_width=3)
        self.play(m.FadeIn(title), m.FadeIn(web), m.FadeIn(axis))
        r, angle = m.ValueTracker(0.01), m.ValueTracker(0.001)
        ray = m.always_redraw(lambda: m.Line(plane.at(0, 0), polar(r.get_value(), angle.get_value()), color=AMBER, stroke_width=6).set_z_index(3))
        bend = m.always_redraw(lambda: m.Arc(radius=0.55, start_angle=0, angle=max(angle.get_value(), 0.001), arc_center=plane.at(0, 0), color=BLUE, stroke_width=5).set_z_index(3))
        dot = m.always_redraw(lambda: m.Dot(polar(r.get_value(), angle.get_value()), radius=0.11, color=INK).set_z_index(5))
        pair = tex(r"(r, \theta) = \left(2, \ \frac{\pi}{3}\right)", size=46).move_to([3.8, 1.9, 0])
        self.play(m.FadeIn(ray), m.FadeIn(dot), m.FadeIn(bend), run_time=0.4)
        self.play(r.animate.set_value(2), run_time=0.9)
        self.play(angle.animate.set_value(math.pi / 3), run_time=1.1)
        self.play(m.FadeIn(pair))
        turn = tex(r"x = r\cos\theta, \quad y = r\sin\theta", size=40, color=MUTED).move_to([3.8, 1.0, 0])
        legs = m.VGroup(m.DashedLine(plane.at(1, math.sqrt(3)), plane.at(1, 0), color=GREEN, stroke_width=3), m.Line(plane.at(0, 0), plane.at(1, 0), color=GREEN, stroke_width=5))
        self.play(m.FadeIn(turn), m.FadeIn(legs))
        self.wait(0.9)
        self.play(m.FadeOut(legs), m.FadeOut(ray), m.FadeOut(dot), m.FadeOut(bend))

        sweep = m.ValueTracker(0.001)
        shape = [lambda a: 3 * math.cos(2 * a)]
        tint = [AMBER]
        line = m.always_redraw(lambda: m.VMobject(color=tint[0], stroke_width=6).set_points_as_corners(
            [polar(shape[0](sweep.get_value() * k / 300), sweep.get_value() * k / 300) for k in range(301)]).set_z_index(3))
        beam = m.always_redraw(lambda: m.Line(plane.at(0, 0), polar(shape[0](sweep.get_value()), sweep.get_value()), color=INK, stroke_width=3).set_z_index(4))
        tip = m.always_redraw(lambda: m.Dot(polar(shape[0](sweep.get_value()), sweep.get_value()), radius=0.1, color=INK).set_z_index(5))
        rose = tex(r"r = 3\cos 2\theta", size=50, color=AMBER).move_to([3.8, 0.05, 0])
        self.play(m.FadeIn(rose), m.FadeIn(line), m.FadeIn(beam), m.FadeIn(tip))
        back = words("si $r$ es negativo, se mide hacia el otro lado", size=28, color=MUTED).move_to([3.8, -0.6, 0])
        self.play(sweep.animate.set_value(math.pi / 2), run_time=2, rate_func=m.linear)
        self.play(sweep.animate.set_value(2 * math.pi), m.FadeIn(back, run_time=0.6), run_time=4.2, rate_func=m.linear)
        same = tex(r"(x^2 + y^2)^3 = 9\,(x^2 - y^2)^2", size=38, color=MUTED).move_to([3.8, -1.35, 0])
        self.play(m.FadeOut(beam), m.FadeOut(tip), m.FadeIn(same))
        self.wait(0.9)
        spiral = tex(r"r = \frac{\theta}{2}", size=50, color=GREEN).move_to([3.8, -2.45, 0])
        petals = m.VMobject(color=AMBER, stroke_width=6).set_points_as_corners([polar(3 * math.cos(4 * math.pi * k / 300), 2 * math.pi * k / 300) for k in range(301)])
        self.add(petals)
        self.remove(line)
        shape[0] = lambda a: a / 2
        tint[0] = GREEN
        sweep.set_value(0.001)
        self.play(petals.animate.set_stroke(opacity=0.25), m.FadeIn(spiral), m.FadeIn(line), m.FadeIn(beam), m.FadeIn(tip))
        self.play(sweep.animate.set_value(2 * math.pi), run_time=3.2, rate_func=m.linear)
        self.wait(0.6)
        end = words("Curvas difíciles en $x$, $y$ quedan en una línea corta", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
