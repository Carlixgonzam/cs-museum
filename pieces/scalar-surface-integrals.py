import math
import manimgx as m
from style import Piece, Space, blend, tiles, tex, words, MUTED, DEEP, TEAL, GREEN, AMBER, INK

FULL = 2 * math.pi


def dome(u, v):
    return 2 * math.cos(v) * math.cos(u), 2 * math.cos(v) * math.sin(u), 2 * math.sin(v)


class Room(Piece):
    def construct(self):
        space = Space(center=(-3.6, -1.3), unit=1.3, turn=20, tilt=26)
        title = words("Una cúpula más pesada arriba que abajo", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        plain = space.solid([(face, "#20303d") for face, _ in tiles(dome, (0, FULL), (0, math.pi / 2), (36, 12))], opacity=0.75)
        radius = words("media esfera de radio 2", size=30, color=MUTED).move_to([3.8, 2.1, 0])
        density = tex("f(x, y, z) = z", size=44, color=AMBER).move_to([3.8, 1.4, 0])
        self.play(m.FadeIn(title), m.FadeIn(space.floor(2)))
        self.play(m.FadeIn(plain), m.FadeIn(radius), m.FadeIn(density))
        rise = m.ValueTracker(0.001)

        def lit():
            top = rise.get_value()
            rows = max(round(top / (math.pi / 2) * 12), 1)
            shown = tiles(dome, (0, FULL), (0, top), (36, rows))
            return space.stack([(face, blend((DEEP, TEAL, GREEN, AMBER), sum(p[2] for p in face) / 8)) for face, _ in shown], opacity=0.95)

        glow = space.live(lit, 2)
        number = m.always_redraw(lambda: m.DecimalNumber(8 * math.pi * math.sin(rise.get_value()) ** 2, num_decimal_places=2, font_size=60, color=GREEN)
                                 .move_to([3.8, 0.5, 0]))
        tally = words("suma de $f$ por pedacitos de área", size=28, color=MUTED).move_to([3.8, -0.1, 0])
        self.play(m.FadeIn(glow), m.FadeIn(number), m.FadeIn(tally))
        self.play(rise.animate.set_value(math.pi / 2 - 0.001), space.turn.animate.set_value(60), run_time=5, rate_func=m.linear)
        self.wait(0.6)
        formula = tex(r"\iint_S z\, dS = \int_0^{2\pi} \! \int_0^{\pi/2} 2\sin v \cdot 4\cos v\, dv\, du = 8\pi", size=28).move_to([3.8, -1.2, 0])
        self.play(m.FadeIn(formula))
        self.wait(1.2)
        level = space.curve(lambda t: (math.sqrt(3) * math.cos(t), math.sqrt(3) * math.sin(t), 1), -0.95, 2.75, INK, width=7, layer=4)
        mean = tex(r"\frac{8\pi}{\text{área}} = \frac{8\pi}{8\pi} = 1", size=42).move_to([3.8, -2.3, 0])
        half = words("la altura promedio es la mitad del radio", size=28, color=MUTED).move_to([3.8, -3.1, 0])
        self.play(m.FadeIn(level), m.FadeIn(mean))
        self.play(m.FadeIn(half))
        self.play(space.turn.animate.set_value(45), run_time=2.4)
        end = words("Se suma una función sobre la superficie, pedacito a pedacito", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
