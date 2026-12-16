import math
import manimgx as m
from style import Piece, Space, tiles, tex, words, MUTED, DEEP, TEAL, GREEN, AMBER, INK

FULL = 2 * math.pi
R = 1.6


class Room(Piece):
    def construct(self):
        space = Space(center=(-3.5, -0.9), unit=1.25, turn=20, tilt=30)
        title = words("Muchas superficies, un mismo borde", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        puff, lean = m.ValueTracker(0), m.ValueTracker(0)

        def skin(r, t):
            h = puff.get_value() * (1 - r * r)
            return R * r * math.cos(t), R * r * math.sin(t) + lean.get_value() * (1 - r * r) ** 2 * 0.9, h

        film = space.live(lambda: space.stack(tiles(skin, (0.001, 1), (0, FULL), (9, 32), (DEEP, TEAL, GREEN), span=(-0.6, 2.2)), opacity=0.85), 1)
        rim = space.curve(lambda t: (R * math.cos(t), R * math.sin(t), 0), 0, FULL, AMBER, width=6, layer=4)
        rule = tex("F = (-y,\\, x,\\, 0)", size=44).move_to([3.8, 2.1, 0])
        curl = tex(r"\operatorname{rot} F = (0, 0, 2)", size=44, color=GREEN).move_to([3.8, 1.4, 0])
        self.play(m.FadeIn(title), m.FadeIn(space.floor(2)))
        self.play(m.FadeIn(rim), m.FadeIn(rule))
        far = m.ValueTracker(0.001)

        def walker():
            t = far.get_value()
            here = (R * math.cos(t), R * math.sin(t), 0)
            return space.pointer(here, (here[0] - 0.9 * math.sin(t), here[1] + 0.9 * math.cos(t), 0), AMBER, 8)

        walk = space.live(walker, 5)
        number = m.always_redraw(lambda: m.DecimalNumber(R * R * far.get_value(), num_decimal_places=2, font_size=56, color=AMBER).move_to([3.8, 0.0, 0]))
        tally = words("circulación por el borde", size=30, color=AMBER).move_to([3.8, 0.6, 0])
        self.play(m.FadeIn(walk), m.FadeIn(number), m.FadeIn(tally))
        self.play(far.animate.set_value(FULL), run_time=3.6, rate_func=m.linear)
        self.play(m.FadeOut(walk), m.FadeIn(film), m.FadeIn(curl))

        spots = [(0.02, 0.0)] + [(0.62, k * FULL / 7) for k in range(7)]
        spin = m.ValueTracker(0)

        def loops():
            group = m.VGroup()
            for r, t in spots:
                ring = [skin(*self.near(r, t, 0.17, spin.get_value() + 5.2 * k / 16)) for k in range(17)]
                group.add(m.VMobject(color=INK, stroke_width=3).set_points_as_corners([space.at(p) for p in ring[:-1]]))
                group.add(space.pointer(ring[-3], ring[-1], INK, 3))
            return group

        eddies = space.live(loops, 3)
        inner = words("flujo del rotacional", size=30, color=GREEN).move_to([3.8, -0.8, 0])
        flow = tex(r"2 \cdot \pi (1.6)^2 = 16.08", size=44, color=GREEN).move_to([3.8, -1.4, 0])
        self.play(m.FadeIn(eddies), m.FadeIn(inner), m.FadeIn(flow), spin.animate.set_value(2), run_time=1.6, rate_func=m.linear)
        self.play(puff.animate.set_value(1.9), spin.animate.set_value(6), run_time=2.8)
        still = words("la superficie cambia, el flujo no", size=30, color=MUTED).move_to([3.8, -2.0, 0])
        self.play(m.FadeIn(still), lean.animate.set_value(0.8), spin.animate.set_value(9), run_time=2)
        self.play(lean.animate.set_value(-0.5), puff.animate.set_value(1.2), space.turn.animate.set_value(50), spin.animate.set_value(12), run_time=2.6)
        law = tex(r"\oint_{\partial S} F \cdot ds = \iint_S \operatorname{rot} F \cdot dS", size=42).move_to([3.8, -2.95, 0])
        self.play(m.FadeIn(law), spin.animate.set_value(13.5), run_time=1.2)
        end = words("El borde ya sabe cuánto gira el campo adentro", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)

    def near(self, r, t, size, a):
        x, y = r * math.cos(t) + size * math.cos(a), r * math.sin(t) + size * math.sin(a)
        return math.hypot(x, y), math.atan2(y, x)
