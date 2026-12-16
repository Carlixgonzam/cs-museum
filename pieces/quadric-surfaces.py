import math
import manimgx as m
from style import Piece, Space, tiles, tex, words, MUTED, DEEP, TEAL, GREEN, AMBER

WIDE = 1.7


def ellipsoid(u, v):
    return 2 * math.sin(v) * math.cos(u), 1.4 * math.sin(v) * math.sin(u), 1.4 * math.cos(v)


def bowl(u, v):
    return 1.5 * v * math.cos(u), 1.5 * v * math.sin(u), 2.6 * v * v - 1.4


def saddle(u, v):
    return u, v, (u * u - v * v) / 2


class Room(Piece):
    def construct(self):
        space = Space(center=(-3.6, -0.5), unit=1.2, turn=25)
        title = words("Un signo cambia toda la forma", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        self.play(m.FadeIn(title))
        whole = (0, 2 * math.pi)
        gallery = [
            (ellipsoid, whole, (0, math.pi), (32, 14), r"\frac{x^2}{a^2} + \frac{y^2}{b^2} + \frac{z^2}{c^2} = 1", "elipsoide: todos los cortes son elipses"),
            (bowl, whole, (0, 1), (32, 10), "z = x^2 + y^2", "paraboloide: círculos y parábolas"),
            (saddle, (-WIDE, WIDE), (-WIDE, WIDE), (16, 16), "z = x^2 - y^2", "silla: sube por un lado y baja por el otro"),
        ]
        turns = [50, 25, 60]
        for (point, across, along, steps, equation, note), turn in zip(gallery, turns):
            shape = space.surface(point, across, along, steps=steps)
            formula = tex(equation, size=48).move_to([3.8, 0.6, 0])
            caption = words(note, size=30, color=MUTED).move_to([3.8, -0.5, 0])
            self.play(m.FadeIn(shape), m.FadeIn(formula), m.FadeIn(caption), run_time=0.8)
            self.play(space.turn.animate.set_value(turn), run_time=2.2)
            self.wait(0.3)
            self.play(m.FadeOut(shape), m.FadeOut(formula), m.FadeOut(caption), run_time=0.5)

        c = m.ValueTracker(1)

        def half(sign):
            def point(u, v):
                gap = math.sqrt(max(-c.get_value(), 0))
                z = gap + (1.75 - gap) * v
                r = math.sqrt(max(z * z + c.get_value(), 0))
                return r * math.cos(u), r * math.sin(u), sign * z

            return point

        def both():
            faces = [face for sign in (-1, 1) for face in tiles(half(sign), whole, (0, 1), (32, 8), span=(-1.75, 1.75))]
            return space.stack(faces)

        shape = space.live(both, 1)
        formula = tex("x^2 + y^2 - z^2 = c", size=50).move_to([3.8, 1.6, 0])
        number = m.always_redraw(lambda: m.VGroup(
            tex("c =", size=46, color=AMBER), m.DecimalNumber(c.get_value(), num_decimal_places=1, font_size=46, color=AMBER)
        ).arrange(m.RIGHT, buff=0.18).move_to([3.8, 0.7, 0]))
        names = [
            words("$c > 0$: una sola hoja", size=32, color=GREEN).move_to([3.8, -0.4, 0]),
            words("$c = 0$: un cono", size=32, color=TEAL).move_to([3.8, -1.05, 0]),
            words("$c < 0$: dos hojas separadas", size=32, color=AMBER).move_to([3.8, -1.7, 0]),
        ]
        self.play(m.FadeIn(shape), m.FadeIn(formula), m.FadeIn(number), m.FadeIn(names[0]))
        self.play(space.turn.animate.set_value(35), run_time=1.4)
        self.play(c.animate.set_value(0), run_time=2.2)
        self.play(m.FadeIn(names[1]))
        self.wait(0.6)
        self.play(c.animate.set_value(-1), run_time=2.2)
        self.play(m.FadeIn(names[2]))
        end = words("Los cortes dicen qué cuádrica es", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
