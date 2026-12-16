import math
import manimgx as m
from style import Piece, Plane, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

FULL = 2 * math.pi
REACH = 2.9


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-3.5, -0.45), unit=1.0)
        title = words("Barrer un área con sectores", size=36, color=MUTED).to_edge(m.UP, buff=0.5)

        def polar(r, angle):
            return plane.at(r * math.cos(angle), r * math.sin(angle))

        def slice_of(r, low, high, color, opacity):
            points = [polar(r, low + (high - low) * k / 12) for k in range(13)]
            return m.Polygon(plane.at(0, 0), *points, color=color, fill_color=color, fill_opacity=opacity, stroke_width=1.2)

        ring = m.Circle(radius=REACH, color=DIM, stroke_width=3).move_to(plane.at(0, 0))
        curve = m.VMobject(color=AMBER, stroke_width=6).set_points_as_corners([polar(REACH * k / 300, FULL * k / 300) for k in range(301)]).set_z_index(5)
        axis = m.Line(plane.at(0, 0), polar(REACH, 0), color=MUTED, stroke_width=2)
        rule = tex(r"r = a\,\theta, \quad 0 \le \theta \le 2\pi", size=42, color=AMBER).move_to([3.8, 2.15, 0])
        self.play(m.FadeIn(title), m.FadeIn(axis), m.FadeIn(rule))
        self.play(m.Create(curve), run_time=1.8)
        one = slice_of(REACH * 9 / 12, FULL * 9 / 12, FULL * 10 / 12, BLUE, 0.6)
        wedge = tex(r"dA = \frac{1}{2}\, r^2\, d\theta", size=46, color=BLUE).move_to([3.8, 1.35, 0])
        tiny = words("un sector delgado, en vez de un rectángulo", size=28, color=MUTED).move_to([3.8, 0.5, 0])
        self.play(m.FadeIn(one), m.FadeIn(wedge))
        self.play(m.FadeIn(tiny))
        self.wait(0.6)
        self.play(m.FadeIn(ring), m.FadeOut(one))
        shown = None
        for count in (8, 16, 32, 64):
            fan = m.VGroup(*[slice_of(REACH * k / count, FULL * k / count, FULL * (k + 1) / count, BLUE, 0.5) for k in range(1, count)])
            share = (count - 1) * (2 * count - 1) / (6 * count ** 2)
            name = words(f"{count} sectores", size=30, color=BLUE).move_to([2.5, -0.2, 0])
            value = tex(f"{share:.4f}", size=46, color=BLUE).move_to([4.8, -0.2, 0])
            fresh = m.VGroup(name, value)
            if shown:
                self.play(m.FadeOut(shown[0], run_time=0.4), m.FadeOut(shown[1], run_time=0.25), m.LaggedStart(*[m.FadeIn(part) for part in fan], lag_ratio=0.08), m.FadeIn(fresh), run_time=1.2)
            else:
                ratio = words("parte del círculo que cubren", size=28, color=MUTED).move_to([3.8, -0.7, 0])
                self.play(m.LaggedStart(*[m.FadeIn(part) for part in fan], lag_ratio=0.08), m.FadeIn(fresh), m.FadeIn(ratio), run_time=1.4)
            shown = (fan, fresh)
            self.wait(0.6)
        area = tex(r"\frac{1}{2}\int_0^{2\pi} a^2\theta^2\, d\theta = \frac{1}{3}\,\pi\,(2\pi a)^2", size=42, color=GREEN).move_to([3.8, -1.65, 0])
        self.play(m.FadeIn(area), shown[0].animate.set_color(GREEN))
        self.wait(1)
        length = tex(r"L = \int_\alpha^\beta \sqrt{r^2 + \left(\frac{dr}{d\theta}\right)^2}\, d\theta", size=38, color=AMBER).move_to([3.8, -2.95, 0])
        bright = curve.copy().set_stroke(width=10).set_z_index(6)
        self.play(m.FadeIn(length), m.Create(bright), run_time=2)
        self.wait(0.8)
        end = words("Una vuelta de la espiral encierra un tercio del círculo", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
