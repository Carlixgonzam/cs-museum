import math
import manimgx as m
from style import Piece, Space, tiles, tex, words, MUTED, DEEP, TEAL, GREEN, BLUE, AMBER

FULL = 2 * math.pi
THICK = 0.25


class Room(Piece):
    def construct(self):
        space = Space(center=(-3.6, -0.5), unit=1.8, turn=25, tilt=22)
        title = words("Una esfera y la lata que la envuelve", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        ball = space.surface(lambda u, v: (math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)), (0, FULL),
                             (-math.pi / 2, math.pi / 2), steps=(32, 16), colors=(DEEP, TEAL, GREEN), opacity=1)
        bend, size = m.ValueTracker(1), m.ValueTracker(1)

        def wall(s, z):
            b = max(bend.get_value(), 0.001)
            k = size.get_value()
            return k * (math.cos(b * s) - 1) / b + k * b, k * math.sin(b * s) / b, k * z

        can = space.live(lambda: space.stack([(face, BLUE) for face, _ in tiles(wall, (-math.pi, math.pi), (-1, 1), (36, 8))], opacity=0.22 + 0.35 * (1 - bend.get_value()), edge=0.8), 3)
        self.play(m.FadeIn(title), m.FadeIn(ball))
        self.play(m.FadeIn(can))
        self.play(space.turn.animate.set_value(50), run_time=1.6)
        low = m.ValueTracker(-0.125)

        def belt():
            a = low.get_value()
            b = min(a + THICK, 1)

            def point(u, z):
                r = math.sqrt(max(1 - z * z, 0)) * 1.004
                return r * math.cos(u), r * math.sin(u), z

            return space.stack([(face, AMBER) for face, _ in tiles(point, (0, FULL), (a, b), (48, 2)) if
                                space.depth(tuple(sum(p[k] for p in face) / 4 - (0, 0, (a + b) / 2)[k] for k in range(3))) > -0.05 or a > 0.45], opacity=0.95, edge=0)

        def hoop():
            a = low.get_value()
            b = min(a + THICK, 1)
            return space.stack([(face, AMBER) for face, _ in tiles(wall, (-math.pi, math.pi), (a, b), (48, 1))], opacity=0.35, edge=0)

        ribbon, band = space.live(belt, 2), space.live(hoop, 4)
        slim = words("una franja delgada a la misma altura", size=30, color=AMBER).move_to([3.8, 2.0, 0])
        self.play(m.FadeIn(ribbon), m.FadeIn(band), m.FadeIn(slim))
        self.play(low.animate.set_value(0.72), run_time=2.6)
        why = words("la de la esfera es más corta, pero más inclinada", size=27, color=MUTED).move_to([3.8, 1.35, 0])
        same = tex(r"2\pi \cos\varphi \cdot \frac{h}{\cos\varphi} = 2\pi h", size=42).move_to([3.8, 0.4, 0])
        tied = words("las dos miden lo mismo", size=30, color=MUTED).move_to([3.8, -0.4, 0])
        self.play(m.FadeIn(why))
        self.play(m.FadeIn(same))
        self.play(m.FadeIn(tied), low.animate.set_value(-0.9), run_time=2.8)
        self.wait(0.6)
        self.play(m.FadeOut(ribbon), m.FadeOut(band), m.FadeOut(ball))
        self.play(bend.animate.set_value(0.001), size.animate.set_value(0.52), space.turn.animate.set_value(0), run_time=3)
        sides = m.VGroup(tex("2\\pi", size=38, color=BLUE).move_to([-3.6, -1.75, 0]), tex("2", size=38, color=BLUE).move_to([-6.8, -0.5, 0]))
        area = tex(r"2\pi \cdot 2 = 4\pi", size=48, color=GREEN).move_to([3.8, -1.4, 0])
        self.play(m.FadeIn(sides), m.FadeIn(area))
        law = tex(r"A = \iint \lVert T_u \times T_v \rVert\, du\, dv", size=42).move_to([3.8, -2.6, 0])
        self.play(m.FadeIn(law))
        end = words("La esfera de radio 1 tiene la misma área que su cilindro", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
