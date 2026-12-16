import math
import manimgx as m
from style import Piece, Space, tex, words, MUTED, DEEP, TEAL, GREEN, AMBER, ORANGE, INK


def f(x, y):
    return math.cos(x) * math.cos(y)


def flat(x, y):
    return 1


def second(x, y):
    return 1 - (x * x + y * y) / 2


def fourth(x, y):
    return second(x, y) + x ** 4 / 24 + x * x * y * y / 4 + y ** 4 / 24


class Room(Piece):
    def construct(self):
        space = Space(center=(-3.5, -0.5), unit=0.98, turn=30, tilt=24)
        title = words("Copiar una superficie cerca de un punto", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        formula = tex(r"f(x, y) = \cos x \cos y", size=44).move_to([3.8, 2.1, 0])
        sheet = space.surface(lambda x, y: (x, y, f(x, y)), (-2.4, 2.4), (-2.4, 2.4), steps=(18, 18), colors=(DEEP, TEAL, GREEN),
                              opacity=0.55, layer=2)
        center = space.dot((0, 0, 1), INK, 0.09, layer=6)
        self.play(m.FadeIn(title), m.FadeIn(formula))
        self.play(m.FadeIn(sheet), m.FadeIn(center))
        near = tex(r"f\left(\tfrac{1}{2}, \tfrac{1}{2}\right) = 0.770", size=38).move_to([3.8, 1.3, 0])
        self.play(m.FadeIn(near))

        def copy(g, radius, layer):
            return space.surface(lambda r, t: (r * math.cos(t), r * math.sin(t), g(r * math.cos(t), r * math.sin(t))),
                                 (0, radius), (0, 2 * math.pi), steps=(9, 36), colors=(ORANGE, AMBER), opacity=0.6, layer=layer)

        stages = [
            (copy(flat, 1.0, 3), "1", "el plano tangente: 1.000", 0.45, 55),
            (copy(second, 1.6, 1), r"1 - \frac{x^2 + y^2}{2}", "con las segundas derivadas: 0.750", -0.75, 25),
            (copy(fourth, 2.2, 3), r"\cdots + \frac{x^4 + 6x^2y^2 + y^4}{24}", "las terceras son cero; con las cuartas: 0.771", -2.1, 60),
        ]
        before = None
        for shape, rule, note, height, turn in stages:
            line = tex(rule, size=36, color=AMBER).move_to([3.8, height, 0])
            caption = words(note, size=28, color=MUTED).next_to(line, m.DOWN, buff=0.15)
            if before:
                self.play(m.FadeOut(before), run_time=0.4)
            self.play(m.FadeIn(shape), m.FadeIn(line), m.FadeIn(caption))
            self.play(space.turn.animate.set_value(turn), run_time=2.6)
            self.wait(0.5)
            before = shape
        mixed = tex(r"f_{xy} = f_{yx}", size=40, color=GREEN).move_to([3.8, -3.35, 0])
        self.play(m.FadeIn(mixed))
        end = words("Más derivadas, mejor copia y en una región más grande", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
