import math
import manimgx as m
from style import Piece, Plane, blend, tex, words, MUTED, DIM, DEEP, TEAL, GREEN, AMBER, RED

P = (1, 1)
SLOPE = (-2, -4)
STEEP = math.sqrt(20)
UPHILL = math.atan2(-4, -2)


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-3.5, -0.7), unit=1.35)
        title = words("En la ladera, ¿hacia dónde se sube más rápido?", size=36, color=MUTED).to_edge(m.UP, buff=0.5)

        def level(c, color, width=3):
            a, b = math.sqrt(4 - c), math.sqrt((4 - c) / 2)
            return m.VMobject(color=color, stroke_width=width).set_points_as_corners(
                [plane.at(a * math.cos(2 * math.pi * k / 80), b * math.sin(2 * math.pi * k / 80)) for k in range(81)])

        rings = m.VGroup(*[level(c, blend((DEEP, TEAL, GREEN), c / 4)) for c in (0, 1, 2, 3)])
        top = m.Dot(plane.at(0, 0), radius=0.05, color=GREEN)
        high = tex("4", size=26, color=MUTED).next_to(top, m.RIGHT, buff=0.1)
        formula = tex("f(x, y) = 4 - x^2 - 2y^2", size=42).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(rings), m.FadeIn(top), m.FadeIn(high), m.FadeIn(formula))
        spot = m.Dot(plane.at(*P), radius=0.1, color=AMBER).set_z_index(5)
        here = tex("(1, 1)", size=32, color=AMBER).next_to(spot, m.UR, buff=0.08)
        self.play(m.FadeIn(spot), m.FadeIn(here))

        angle = m.ValueTracker(UPHILL - 2.6)

        def rate():
            return STEEP * math.cos(angle.get_value() - UPHILL)

        def shade():
            return GREEN if rate() >= 0 else RED

        def walk():
            a = angle.get_value()
            return plane.arrow(P[0] + math.cos(a), P[1] + math.sin(a), shade(), start=P).set_z_index(4)

        step = m.always_redraw(walk)
        turn = m.Circle(radius=1.35, color=DIM, stroke_width=2).move_to(plane.at(*P))
        rule = words("pendiente en la dirección $u$", size=30, color=MUTED).move_to([3.8, 1.2, 0])
        number = m.always_redraw(lambda: m.DecimalNumber(rate(), num_decimal_places=2, font_size=64, color=shade()).move_to([3.8, 0.4, 0]))
        self.play(m.FadeIn(turn), m.FadeIn(step), m.FadeIn(rule), m.FadeIn(number))
        self.play(angle.animate.set_value(UPHILL - math.pi / 2), run_time=2)
        along = m.DashedLine(plane.at(P[0] - 1.5, P[1] + 0.75), plane.at(P[0] + 1.5, P[1] - 0.75), color=MUTED, stroke_width=2)
        still = words("por la curva de nivel: ni sube ni baja", size=30, color=MUTED).move_to([3.8, -0.4, 0])
        self.play(m.FadeIn(along), m.FadeIn(still))
        self.wait(1.4)
        self.play(angle.animate.set_value(UPHILL), run_time=2.2)
        most = words("la máxima: perpendicular a la curva", size=30, color=GREEN).move_to([3.8, -0.95, 0])
        self.play(m.FadeIn(most))
        self.wait(1.2)
        slope = tex(r"\nabla f(1, 1) = (-2, -4)", size=42, color=AMBER).move_to([3.8, -1.85, 0])
        dot = tex(r"D_u f = \nabla f \cdot u = \lVert \nabla f \rVert \cos\theta", size=42).move_to([3.8, -2.7, 0])
        self.play(m.FadeIn(slope))
        self.play(m.FadeIn(dot))
        self.play(angle.animate.set_value(UPHILL + 2 * math.pi), run_time=4)
        end = words("El gradiente apunta hacia la subida más fuerte", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
