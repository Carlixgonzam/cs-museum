import manimgx as m
from style import Piece, Space, tex, words, MUTED, DEEP, TEAL, GREEN, AMBER, RED, BLUE


def f(x, y):
    return x ** 3 / 3 - x + y ** 3 / 3 - y


class Room(Piece):
    def construct(self):
        space = Space(center=(-3.6, -0.5), unit=1.15, turn=25, tilt=34)
        title = words("¿Dónde queda horizontal la superficie?", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        formula = tex(r"f(x, y) = \tfrac{x^3}{3} - x + \tfrac{y^3}{3} - y", size=40).move_to([3.8, 2.1, 0])
        sheet = space.surface(lambda x, y: (x, y, f(x, y)), (-2, 2), (-2, 2), steps=(20, 20), colors=(DEEP, TEAL, GREEN))
        self.play(m.FadeIn(title), m.FadeIn(formula))
        self.play(m.FadeIn(sheet))
        self.play(space.turn.animate.set_value(50), run_time=2)
        zero = tex(r"\nabla f = (x^2 - 1,\; y^2 - 1) = (0, 0)", size=38).move_to([3.8, 1.3, 0])
        self.play(m.FadeIn(zero))

        groups = [
            ([(-1, -1)], AMBER, "máximo local", r"D = 4,\; f_{xx} = -2", 0.35, 30),
            ([(1, 1)], BLUE, "mínimo local", r"D = 4,\; f_{xx} = 2", -0.55, 55),
            ([(1, -1), (-1, 1)], RED, "silla", r"D = -4", -1.45, 20),
        ]
        for spots, color, name, test, height, turn in groups:
            marks = m.VGroup()
            for x, y in spots:
                z = f(x, y)
                marks.add(space.patch([(x + a, y + b, z) for a, b in ((-0.55, -0.55), (0.55, -0.55), (0.55, 0.55), (-0.55, 0.55))],
                                      color, 0.35, layer=4))
                marks.add(space.dot((x, y, z), color, 0.1, layer=5))
            label = words(name, size=36, color=color).move_to([2.1, height, 0])
            rule = tex(test, size=36).move_to([5.1, height, 0])
            self.play(m.FadeIn(marks), m.FadeIn(label))
            self.play(space.turn.animate.set_value(turn), m.FadeIn(rule), run_time=2.2)
            self.wait(0.5)
        saddle = words("en una silla sube en una dirección y baja en otra", size=28, color=MUTED).move_to([3.8, -2.1, 0])
        determinant = tex(r"D = f_{xx} f_{yy} - f_{xy}^2", size=42, color=GREEN).move_to([3.8, -2.9, 0])
        self.play(m.FadeIn(saddle))
        self.play(m.FadeIn(determinant))
        self.play(space.turn.animate.set_value(65), run_time=2.6)
        end = words("Gradiente cero da candidatos; la hessiana los distingue", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
