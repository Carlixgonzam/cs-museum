import math
import manimgx as m
from style import Piece, Space, tex, words, MUTED, DEEP, TEAL, GREEN, BLUE, AMBER, RED, INK


def f(x, y):
    return 3 - x * x / 2 - y * y / 4


class Room(Piece):
    def construct(self):
        space = Space(center=(-3.6, -1.3), unit=1.0, turn=62, tilt=30)
        title = words("Si el campo es un gradiente, el trabajo es subir", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        hill = space.surface(lambda x, y: (x, y, f(x, y)), (-2.2, 2.2), (-2.2, 2.2), steps=(16, 16), colors=(DEEP, TEAL, GREEN), opacity=0.8)
        given = tex(r"F = \nabla f, \quad f = 3 - \tfrac{x^2}{2} - \tfrac{y^2}{4}", size=40).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(space.floor(2)))
        self.play(m.FadeIn(hill), m.FadeIn(given))
        a, b = (2, 0), (0, 2)
        ends = m.VGroup(space.dot((*a, f(*a)), INK, 0.1, layer=6), space.dot((*b, f(*b)), INK, 0.1, layer=6))
        names = m.VGroup(space.label("A", (*a, f(*a)), shift=(-0.1, -0.35)), space.label("B", (*b, f(*b)), shift=(0.25, 0.28)))
        self.play(m.FadeIn(ends), m.FadeIn(names))

        def trip(place, color, name, height):
            now = m.ValueTracker(0.001)

            def spot(s):
                x, y = place(s)
                return x, y, f(x, y)

            trail = space.live(lambda: m.VMobject(color=color, stroke_width=7).set_points_as_corners(
                [space.at(spot(now.get_value() * k / 50)) for k in range(51)]), 4)
            dot = space.live(lambda: m.Dot(space.at(spot(now.get_value())), radius=0.11, color=color), 7)
            label = words(name, size=32, color=color).move_to([2.9, height, 0])
            number = m.always_redraw(lambda: m.DecimalNumber(spot(now.get_value())[2] - f(*a), num_decimal_places=2, font_size=52, color=color)
                                     .move_to([5.4, height, 0]))
            self.play(m.FadeIn(trail), m.FadeIn(dot), m.FadeIn(label), m.FadeIn(number), run_time=0.6)
            self.play(now.animate.set_value(1), run_time=3.2)
            self.play(m.FadeOut(dot), run_time=0.3)

        trip(lambda s: (2 * math.cos(s * math.pi / 2), 2 * math.sin(s * math.pi / 2)), AMBER, "por el arco", 1.0)
        trip(lambda s: (2 - 2 * s, 2 * s), BLUE, "por la recta", 0.3)
        trip(lambda s: (2 - 2 * s - 1.6 * math.sin(math.pi * s), 2 * s - 1.9 * math.sin(math.pi * s)), RED, "por la cima", -0.4)
        self.play(space.turn.animate.set_value(30), run_time=2.2)
        law = tex(r"\int_c \nabla f \cdot ds = f(B) - f(A) = 2 - 1 = 1", size=36, color=GREEN).move_to([3.8, -1.5, 0])
        self.play(m.FadeIn(law))
        self.wait(0.8)
        loop = tex(r"\oint \nabla f \cdot ds = 0", size=42).move_to([3.8, -2.6, 0])
        self.play(m.FadeIn(loop))
        self.play(space.turn.animate.set_value(60), run_time=2)
        end = words("Solo importa dónde se empieza y dónde se termina", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
