import math
import manimgx as m
from style import Piece, Space, tiles, tex, words, MUTED, DEEP, TEAL, GREEN, BLUE, AMBER, RED

BIG, SMALL = 1.45, 0.62


class Room(Piece):
    def construct(self):
        space = Space(center=(-3.6, -0.7), unit=1.2, turn=20, tilt=32)
        title = words("Doblar una hoja hasta cerrarla", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        tube, ring = m.ValueTracker(0.001), m.ValueTracker(0.001)

        def place(u, v):
            a, b = tube.get_value(), ring.get_value()
            side = SMALL / a * math.sin(a * v)
            lift = SMALL / a * (1 - math.cos(a * v))
            scale = 0.52 + 0.48 * b
            far = BIG / b
            x = (far + side) * math.cos(b * u) - far + BIG * b
            return scale * x, scale * (far + side) * math.sin(b * u), scale * lift

        def sheet():
            return space.stack(tiles(place, (-math.pi, math.pi), (-math.pi, math.pi), (36, 16), (DEEP, TEAL, GREEN), span=(0, 1.3)), opacity=0.92)

        skin = space.live(sheet, 1)
        name = words("la hoja tiene dos coordenadas: $u$ y $v$", size=30, color=MUTED).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title))
        self.play(m.FadeIn(skin), m.FadeIn(name))
        self.wait(0.6)
        first = words("se junta un borde con el otro: un tubo", size=30, color=BLUE).move_to([3.8, 1.4, 0])
        self.play(tube.animate.set_value(1), m.FadeIn(first), run_time=2.8)
        second = words("se juntan las puntas: un toro", size=30, color=GREEN).move_to([3.8, 0.8, 0])
        self.play(ring.animate.set_value(1), m.FadeIn(second), run_time=3.2)
        rule = m.VGroup(
            tex(r"x = (R + r\cos v)\cos u", size=38),
            tex(r"y = (R + r\cos v)\sin u", size=38),
            tex(r"z = r\sin v", size=38),
        ).arrange(m.DOWN, buff=0.2).move_to([3.8, -0.4, 0])
        self.play(m.FadeIn(rule))
        self.play(space.turn.animate.set_value(45), run_time=2)

        u, v = m.ValueTracker(-0.35), m.ValueTracker(2.2)

        def spot():
            return place(u.get_value(), v.get_value())

        def along_u():
            a = u.get_value()
            return -math.sin(a), math.cos(a), 0

        def along_v():
            a, b = u.get_value(), v.get_value()
            return math.cos(b) * math.cos(a), math.cos(b) * math.sin(a), math.sin(b)

        def out():
            a, b = u.get_value(), v.get_value()
            return math.sin(b) * math.cos(a), math.sin(b) * math.sin(a), -math.cos(b)

        def ray(way, color, width=6):
            return space.live(lambda: space.pointer(spot(), [p + 0.95 * d for p, d in zip(spot(), way())], color, width), 4)

        dot = space.live(lambda: m.Dot(space.at(spot()), radius=0.09, color=AMBER), 5)
        one, two, three = ray(along_u, BLUE), ray(along_v, RED), ray(out, AMBER, 8)
        law = tex("T_u", r"\times", "T_v", "= n", size=50).move_to([3.8, -2.2, 0])
        law[0].set_color(BLUE)
        law[2].set_color(RED)
        law[3].set_color(AMBER)
        self.play(m.FadeIn(dot), m.FadeIn(one), m.FadeIn(two), m.FadeIn(law[0]), m.FadeIn(law[2]))
        self.play(m.FadeIn(three), m.FadeIn(law[1]), m.FadeIn(law[3]))
        self.play(u.animate.set_value(1.75), run_time=3)
        self.play(v.animate.set_value(1.8), run_time=1.6)
        end = words("Dos parámetros recorren la superficie, y sus tangentes dan la normal", size=34).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
