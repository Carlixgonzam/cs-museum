import math
import manimgx as m
from style import Piece, Space, tex, words, MUTED, DEEP, TEAL, GREEN, INK, AMBER, RED

REACH = 1.5


def f(x, y):
    below = x * x + y ** 4
    return 2 * x * y * y / below if below > 1e-12 else 0


def place(u, y):
    ridge = y * y
    if abs(u) <= 0.5:
        x = ridge * math.tan(u * math.pi / 2)
    else:
        x = math.copysign(ridge * (REACH / ridge) ** (2 * abs(u) - 1), u)
    return x, y, f(x, y)


class Room(Piece):
    def construct(self):
        space = Space(center=(-3.6, -0.5), unit=1.75, turn=40, tilt=34)
        title = words("Acercarse al origen por distintos caminos", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        formula = tex(r"f(x, y) = \frac{2xy^2}{x^2 + y^4}", size=46).move_to([3.8, 1.9, 0])
        sheet = space.surface(place, (-1, 1), (-1.2, 1.2), steps=(32, 25), colors=(DEEP, TEAL, GREEN), opacity=0.85)
        self.play(m.FadeIn(title), m.FadeIn(formula))
        self.play(m.FadeIn(sheet))
        self.play(space.turn.animate.set_value(10), run_time=2.2)

        left = m.ValueTracker(1)

        def walk(path, color):
            def spot(s):
                x, y = path(s)
                return x, y, f(x, y)

            trail = space.live(lambda: m.VMobject(color=color, stroke_width=6).set_points_as_corners(
                [space.at(spot(1 + (left.get_value() - 1) * k / 50)) for k in range(51)]), 4)
            dot = space.live(lambda: m.Dot(space.at(spot(left.get_value())), radius=0.1, color=color), 5)
            number = m.always_redraw(lambda: m.DecimalNumber(spot(left.get_value())[2], num_decimal_places=2, font_size=60, color=color).move_to([3.8, 0.55, 0]))
            return trail, dot, number

        def along(slope):
            return lambda s: (1.2 * s, 1.2 * slope * s)

        lines = [(along(1), INK, "$y = x$"), (along(-0.5), INK, "$y = -x/2$")]
        shown = []
        for path, color, name in lines:
            left.set_value(1)
            trail, dot, number = walk(path, color)
            label = words("por la recta " + name, size=32, color=color).move_to([3.8, -0.15, 0])
            self.play(m.FadeIn(trail), m.FadeIn(dot), m.FadeIn(number), m.FadeIn(label), run_time=0.6)
            self.play(left.animate.set_value(0.0005), run_time=2.2)
            self.wait(0.4)
            kept = space.curve(lambda t, path=path: (*path(t), f(*path(t))), 0.0005, 1, color, width=4, layer=3)
            self.add(kept)
            shown.append(kept)
            self.play(m.FadeOut(trail), m.FadeOut(dot), m.FadeOut(number), m.FadeOut(label), run_time=0.4)
        zero = words("por cualquier recta: 0", size=34, color=INK).move_to([3.8, -1.0, 0])
        self.play(m.FadeIn(zero))
        left.set_value(1)
        trail, dot, number = walk(lambda s: (1.44 * s * s, 1.2 * s), AMBER)
        label = words("por la parábola $x = y^2$", size=32, color=AMBER).move_to([3.8, -0.15, 0])
        self.play(m.FadeIn(trail), m.FadeIn(dot), m.FadeIn(number), m.FadeIn(label), run_time=0.6)
        self.play(left.animate.set_value(0.02), run_time=2.6)
        one = words("por la parábola: 1", size=34, color=AMBER).move_to([3.8, -1.65, 0])
        self.play(m.FadeIn(one))
        none = words("dos respuestas distintas: no hay límite", size=32, color=RED).move_to([3.8, -2.6, 0])
        self.play(m.FadeIn(none))
        self.play(space.turn.animate.set_value(22), run_time=2.4)
        end = words("El límite existe solo si todos los caminos coinciden", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
