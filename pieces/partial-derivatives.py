import manimgx as m
from style import Piece, Space, tex, words, MUTED, BLUE, RED, AMBER, DEEP, TEAL, GREEN


def f(x, y):
    return 3 - x * x / 2 - y * y / 4


def tangent(x, y):
    return 2.25 - (x - 1) - (y - 1) / 2


class Room(Piece):
    def construct(self):
        space = Space(center=(-3.6, -1.5), unit=1.1, turn=62, tilt=28)
        title = words("¿Qué tan inclinada está la superficie?", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        sheet = space.surface(lambda x, y: (x, y, f(x, y)), (-2, 2), (-2, 2), colors=(DEEP, TEAL, GREEN), opacity=0.8)
        point = space.dot((1, 1, f(1, 1)), AMBER, 0.1, layer=6)
        formula = tex(r"f(x, y) = 3 - \tfrac{x^2}{2} - \tfrac{y^2}{4}", size=42).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(space.floor(2)))
        self.play(m.FadeIn(sheet), m.FadeIn(formula))
        self.play(m.FadeIn(point))
        self.wait(0.6)

        first = space.curve(lambda t: (t, 1, f(t, 1)), -2, 2, BLUE, width=6, layer=3)
        first_line = space.line((0.1, 1, tangent(0.1, 1)), (1.9, 1, tangent(1.9, 1)), BLUE, 6, layer=5)
        first_wall = space.patch([(-2, 1, 0), (2, 1, 0), (2, 1, 3), (-2, 1, 3)], BLUE, 0.16, layer=2)
        first_rule = words("con $y = 1$ fija", size=30, color=MUTED).move_to([3.8, 1.2, 0])
        first_slope = tex(r"\frac{\partial f}{\partial x}(1, 1) = -1", size=42, color=BLUE).move_to([3.8, 0.45, 0])
        self.play(m.FadeIn(first_wall), m.FadeIn(first), m.FadeIn(first_rule))
        self.play(m.FadeIn(first_line), m.FadeIn(first_slope))
        self.wait(1.4)
        self.play(m.FadeOut(first_wall))

        second = space.curve(lambda t: (1, t, f(1, t)), -2, 2, RED, width=6, layer=3)
        second_line = space.line((1, 0, tangent(1, 0)), (1, 2, tangent(1, 2)), RED, 6, layer=5)
        second_wall = space.patch([(1, -2, 0), (1, 2, 0), (1, 2, 3), (1, -2, 3)], RED, 0.16, layer=2)
        second_rule = words("con $x = 1$ fija", size=30, color=MUTED).move_to([3.8, -0.45, 0])
        second_slope = tex(r"\frac{\partial f}{\partial y}(1, 1) = -\frac{1}{2}", size=42, color=RED).move_to([3.8, -1.2, 0])
        self.play(space.turn.animate.set_value(22), run_time=2)
        self.play(m.FadeIn(second_wall), m.FadeIn(second), m.FadeIn(second_rule))
        self.play(m.FadeIn(second_line), m.FadeIn(second_slope))
        self.wait(1.4)
        self.play(m.FadeOut(second_wall))

        corners = [(x, y, tangent(x, y)) for x, y in ((0.1, 0), (1.9, 0), (1.9, 2), (0.1, 2))]
        flat = space.patch(corners, AMBER, 0.35, layer=4)
        both = tex(r"z = \tfrac{9}{4} - (x - 1) - \tfrac{1}{2}(y - 1)", size=42, color=AMBER).move_to([3.8, -2.6, 0])
        self.play(m.FadeIn(flat), m.FadeIn(both))
        self.play(space.turn.animate.set_value(70), run_time=3.4)
        end = words("Dos pendientes bastan para armar el plano tangente", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
