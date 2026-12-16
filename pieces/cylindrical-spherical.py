import math
import manimgx as m
from style import Piece, Space, grow, tex, words, MUTED, DEEP, BLUE, TEAL, AMBER, RED, GREEN

SIDE = math.radians(55)
R, Z, RHO = 1.5, 2, 2.5
LEAN = math.atan2(R, Z)
FLAT = (R * math.cos(SIDE), R * math.sin(SIDE), 0)
SPOT = (FLAT[0], FLAT[1], Z)


class Room(Piece):
    def construct(self):
        space = Space(center=(-3.6, -1.3), unit=1.1, turn=15)
        title = words("El mismo punto, con otras tres medidas", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(space.floor(2), space.axes(reach=2.5, height=3.2))
        spot = space.dot(SPOT, AMBER, 0.11, layer=6)
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(spot))

        first = words("cilíndricas", size=34, color=MUTED).move_to([3.8, 2.1, 0])
        around = space.curve(lambda t: (0.7 * math.cos(t), 0.7 * math.sin(t), 0), 0, SIDE, RED)
        out = space.arrow(FLAT, BLUE)
        up = space.arrow(SPOT, TEAL, start=FLAT)
        parts = tex("(", "r", ",\\,", "\\theta", ",\\,", "z", ")", size=50).move_to([3.8, 1.35, 0])
        for k, color in ((1, BLUE), (3, RED), (5, TEAL)):
            parts[k].set_color(color)
        self.play(m.FadeIn(first), m.FadeIn(parts[0], parts[2], parts[4], parts[6]))
        self.add(out)
        self.play(out.grown.animate.set_value(1), m.FadeIn(parts[1]))
        self.play(m.FadeIn(around), m.FadeIn(parts[3]))
        self.add(up)
        self.play(up.grown.animate.set_value(1), m.FadeIn(parts[5]))
        rules = tex(r"x = r\cos\theta \quad y = r\sin\theta", size=36).move_to([3.8, 0.6, 0])
        self.play(m.FadeIn(rules))
        tube = space.surface(lambda u, v: (R * math.cos(u), R * math.sin(u), v), (0, 2 * math.pi), (0, 3), steps=(32, 8),
                             colors=(DEEP, BLUE), opacity=0.3, layer=2)
        tube_rule = words("si $r$ es fijo, queda un cilindro", size=28, color=BLUE).move_to([3.8, -0.05, 0])
        self.play(m.FadeIn(tube), m.FadeIn(tube_rule))
        self.play(space.turn.animate.set_value(40), run_time=2.6)
        self.play(m.FadeOut(tube), m.FadeOut(up), m.FadeOut(out))

        second = words("esféricas", size=34, color=MUTED).move_to([3.8, -0.95, 0])
        names = tex("(", "\\rho", ",\\,", "\\theta", ",\\,", "\\varphi", ")", size=50).move_to([3.8, -1.65, 0])
        for k, color in ((1, AMBER), (3, RED), (5, GREEN)):
            names[k].set_color(color)
        ray = space.arrow(SPOT, AMBER, width=7, layer=4)
        tilt = space.curve(lambda t: (math.sin(t) * math.cos(SIDE), math.sin(t) * math.sin(SIDE), math.cos(t)), 0, LEAN, GREEN)
        shade = space.dashes((0, 0, 0), FLAT, MUTED, 3)
        post = space.dashes(FLAT, SPOT, MUTED, 3)
        self.play(m.FadeIn(second), m.FadeIn(names[0], names[2], names[3], names[4], names[6]))
        self.add(ray)
        self.play(ray.grown.animate.set_value(1), m.FadeIn(names[1]), m.FadeIn(shade), m.FadeIn(post))
        self.play(m.FadeIn(tilt), m.FadeIn(names[5]))
        more = tex(r"r = \rho\sin\varphi \quad z = \rho\cos\varphi", size=36).move_to([3.8, -2.4, 0])
        self.play(m.FadeIn(more))
        dome = space.surface(lambda u, v: (RHO * math.sin(v) * math.cos(u), RHO * math.sin(v) * math.sin(u), RHO * math.cos(v)),
                             (0, 2 * math.pi), (0, math.pi / 2), steps=(32, 9), colors=(DEEP, TEAL, GREEN), opacity=0.3, layer=2)
        dome_rule = words("si $\\rho$ es fijo, queda una esfera", size=28, color=AMBER).move_to([3.8, -3.05, 0])
        self.play(m.FadeIn(dome), m.FadeIn(dome_rule))
        self.play(space.turn.animate.set_value(10), run_time=2.8)
        end = words("Las coordenadas se escogen según la forma del problema", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
