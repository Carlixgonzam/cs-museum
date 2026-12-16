import math
import manimgx as m
from style import Piece, Plane, Space, blend, tex, words, MUTED, DIM, AMBER, DEEP, TEAL, GREEN

LEVELS = [3, 2, 1, 0]


def hill(r, t):
    return (2 * r * math.cos(t), math.sqrt(2) * r * math.sin(t), 4 - 4 * r * r)


def ring(c, t):
    r = math.sqrt(max(4 - c, 0)) / 2
    return (2 * r * math.cos(t), math.sqrt(2) * r * math.sin(t), c)


class Room(Piece):
    def construct(self):
        space = Space(center=(-3.6, -1.6), unit=1.0, turn=50, tilt=28)
        plane = Plane(center=(3.6, -0.5), unit=1.15)
        title = words("Una montaña y su mapa", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        formula = tex("f(x, y) = 4 - x^2 - 2y^2", size=38).move_to([-3.6, -3.35, 0])
        mountain = space.surface(hill, (0, 1), (0, 2 * math.pi), steps=(10, 36), colors=(DEEP, TEAL, GREEN))
        self.play(m.FadeIn(title), m.FadeIn(space.floor(2)))
        self.play(m.FadeIn(mountain), m.FadeIn(formula))
        self.play(space.turn.animate.set_value(20), run_time=2.4)

        axes = m.VGroup(
            m.Line(plane.at(-2.5, 0), plane.at(2.5, 0), color=DIM, stroke_width=2),
            m.Line(plane.at(0, -1.9), plane.at(0, 1.9), color=DIM, stroke_width=2),
        )
        seen = words("visto desde arriba", size=28, color=MUTED).move_to([3.6, 2.2, 0])
        self.play(m.FadeIn(axes), m.FadeIn(seen))
        height = m.ValueTracker(3.9)
        blade = space.live(lambda: m.Polygon(
            *[space.at((x, y, height.get_value())) for x, y in ((2.2, -1.8), (2.2, 1.8), (-2.2, 1.8), (-2.2, -1.8))],
            color=AMBER, fill_color=AMBER, fill_opacity=0.12, stroke_width=1.5), 4)
        cut = space.live(lambda: m.VMobject(color=AMBER, stroke_width=5).set_points_as_corners(
            [space.at(ring(height.get_value(), 2 * math.pi * k / 60)) for k in range(61)]), 5)
        traced = m.always_redraw(lambda: m.VMobject(color=AMBER, stroke_width=5).set_points_as_corners(
            [plane.at(*ring(height.get_value(), 2 * math.pi * k / 60)[:2]) for k in range(61)]))
        number = m.always_redraw(lambda: m.VGroup(
            tex("z =", size=40, color=AMBER), m.DecimalNumber(height.get_value(), num_decimal_places=1, font_size=40, color=AMBER)
        ).arrange(m.RIGHT, buff=0.15).move_to([3.6, -3.35, 0]))
        self.play(m.FadeIn(blade), m.FadeIn(cut), m.FadeIn(traced), m.FadeIn(number))
        for c in LEVELS:
            self.play(height.animate.set_value(c), run_time=1.3)
            shade = blend((DEEP, TEAL, GREEN), c / 4)
            low = space.curve(lambda t, c=c: ring(c, t), 0, 2 * math.pi, AMBER, width=2.5, layer=3)
            flat = m.VMobject(color=shade, stroke_width=4).set_points_as_corners(
                [plane.at(*ring(c, 2 * math.pi * k / 60)[:2]) for k in range(61)])
            spot = plane.at(math.sqrt(4 - c), 0)
            tag = tex(str(c), size=26, color=MUTED).move_to([spot[0] - 0.12, spot[1] + 0.16, 0])
            self.add(low, flat)
            self.play(m.FadeIn(tag), run_time=0.4)
        self.play(m.FadeOut(blade), m.FadeOut(cut), m.FadeOut(traced), m.FadeOut(number))
        close = words("donde se juntan, la subida es más fuerte", size=30, color=MUTED).move_to([3.6, -3.1, 0])
        self.play(m.FadeIn(close))
        self.play(space.turn.animate.set_value(60), run_time=2.6)
        end = words("Cada curva de nivel junta los puntos de igual altura", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
