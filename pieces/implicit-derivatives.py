import math
import manimgx as m
from style import Piece, Plane, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK


def spot(turn):
    c, s = math.cos(turn), math.sin(turn)
    r = 6 * s * c / (s ** 3 + c ** 3)
    return r * c, r * s


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-4.1, -0.95), unit=0.78)
        at = plane.at
        title = words("La tangente a la hoja de Descartes", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(at(-3.4, 0), at(4.1, 0), color=MUTED, stroke_width=2), m.Line(at(0, -3), at(0, 4.2), color=MUTED, stroke_width=2))

        def road(low, high):
            points = [spot(low + (high - low) * k / 240) for k in range(241)]
            return m.VMobject(color=BLUE, stroke_width=6).set_points_as_corners([at(x, y) for x, y in points if -3.2 <= x and -3.0 <= y]).set_z_index(2)

        loop = road(0, math.pi / 2)
        tails = [road(-0.6, 0), road(math.pi / 2 + 0.6, math.pi / 2)]
        rule = tex("x^3 + y^3 = 6xy", size=50, color=BLUE).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(rule))
        self.play(m.Create(loop), run_time=1.6)
        self.play(*[m.Create(tail) for tail in tails], run_time=0.8)
        hard = words("despejar $y$ sería muy largo: no hace falta", size=28, color=MUTED).move_to([3.8, 1.45, 0])
        self.play(m.FadeIn(hard))
        self.wait(0.5)
        both = tex("3x^2", "+ 3y^2", "y'", "= 6y + 6x", "y'", size=46).move_to([3.8, 0.55, 0])
        for k in (2, 4):
            both[k].set_color(AMBER)
        note = words("cada $y$ deja un factor $y'$", size=28, color=AMBER).move_to([3.8, -0.1, 0])
        self.play(m.FadeIn(both))
        self.play(m.FadeIn(note))
        self.wait(0.6)
        solved = tex(r"y' = \frac{2y - x^2}{y^2 - 2x}", size=48, color=GREEN).move_to([3.8, -1.1, 0])
        self.play(m.FadeIn(solved))
        turn = m.ValueTracker(math.pi / 4)
        now = turn.get_value

        def lean():
            x, y = spot(now())
            dx, dy = y * y - 2 * x, 2 * y - x * x
            size = math.hypot(dx, dy) or 1
            return m.Line(at(x - 1.5 * dx / size, y - 1.5 * dy / size), at(x + 1.5 * dx / size, y + 1.5 * dy / size), color=GREEN, stroke_width=6).set_z_index(4)

        tangent = m.always_redraw(lean)
        dot = m.always_redraw(lambda: m.Dot(at(*spot(now())), radius=0.11, color=INK).set_z_index(6))
        here = tex(r"(3, 3): \quad y' = \frac{6 - 9}{9 - 6} = -1", size=42).move_to([3.8, -2.5, 0])
        self.play(m.FadeIn(tangent), m.FadeIn(dot), m.FadeIn(here))
        self.wait(1)

        def report():
            x, y = spot(now())
            run = y * y - 2 * x
            run = math.copysign(max(abs(run), 1e-6), run)
            slope = max(-99, min(99, (2 * y - x * x) / run))
            return m.VGroup(tex(f"({x:.2f},\\ {y:.2f})", size=42), tex(f"y' = {slope:.2f}", size=42, color=GREEN)).arrange(m.RIGHT, buff=0.6).move_to([3.8, -2.5, 0])

        live = m.always_redraw(report)
        self.play(m.FadeOut(here, run_time=0.2), m.FadeIn(live), run_time=0.3)
        self.play(turn.animate.set_value(0.3), run_time=2.6)
        self.play(turn.animate.set_value(1.15), run_time=3.4)
        self.wait(0.8)
        end = words("Se deriva la ecuación entera y después se despeja $y'$", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
