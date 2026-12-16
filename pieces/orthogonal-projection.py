import math
import manimgx as m
from style import Piece, Space, grow, tex, words, MUTED, BLUE, TEAL, AMBER, RED, GREEN

B1 = (1, 1, 0)
B2 = (1, -1, 1)
V = (1, 1, 3)
SHADOW = (2, 0, 1)
AWAY = (-1, 1, 2)


def inside(s, t):
    return tuple(s * a + t * b for a, b in zip(B1, B2))


class Room(Piece):
    def construct(self):
        space = Space(center=(-2.9, -0.7), unit=0.92, turn=85)
        title = words("¿Cuál punto del plano queda más cerca?", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        sheet = space.patch([inside(-1, -1), inside(1.7, -1), inside(1.7, 1.7), inside(-1, 1.7)], BLUE, 0.28, layer=1)
        v = space.arrow(V, AMBER, width=8, layer=5)
        v_name = space.label("v", V, color=AMBER)
        self.play(m.FadeIn(title), m.FadeIn(sheet))
        self.add(v)
        self.play(v.grown.animate.set_value(1), m.FadeIn(v_name))
        s, t = m.ValueTracker(-0.6), m.ValueTracker(0.1)

        def spot():
            return inside(s.get_value(), t.get_value())

        def distance():
            return math.dist(V, spot())

        dot = space.live(lambda: m.Dot(space.at(spot()), radius=0.1, color=RED), 4)
        gap = space.live(lambda: space.segment(V, spot(), RED, 4), 3)
        label = words("distancia hasta $v$", size=32, color=MUTED).move_to([3.8, 2.0, 0])
        number = m.always_redraw(lambda: m.DecimalNumber(distance(), num_decimal_places=2, font_size=64, color=RED).move_to([3.8, 1.2, 0]))
        self.play(m.FadeIn(dot), m.FadeIn(gap))
        self.play(m.FadeIn(label), m.FadeIn(number))
        self.wait(0.5)
        self.play(s.animate.set_value(1.6), t.animate.set_value(1.5), run_time=1.8)
        self.play(s.animate.set_value(1.6), t.animate.set_value(-0.3), run_time=1.8)
        self.play(s.animate.set_value(1), t.animate.set_value(1), run_time=1.8)
        corner = space.square_corner(AWAY, (-2, 0, -1), at=SHADOW)
        shadow = space.arrow(SHADOW, GREEN, width=8, layer=4)
        self.play(m.FadeIn(corner))
        grow(self, shadow)
        self.play(space.turn.animate.set_value(52), run_time=3)
        lowest = words("la menor: el segmento cae perpendicular", size=28, color=MUTED).move_to([3.8, 0.45, 0])
        self.play(m.FadeIn(lowest))
        self.wait(1)

        b1 = space.arrow(B1, BLUE, layer=3)
        b2 = space.arrow(B2, TEAL, layer=3)
        grow(self, b1, b2)
        base = tex("b_1 = (1, 1, 0)", "\\quad", "b_2 = (1, -1, 1)", size=34).move_to([3.8, -0.4, 0])
        base[0].set_color(BLUE)
        base[2].set_color(TEAL)
        formula = tex(r"\frac{v \cdot b_1}{b_1 \cdot b_1}\, b_1 + \frac{v \cdot b_2}{b_2 \cdot b_2}\, b_2", size=40).move_to([3.8, -1.4, 0])
        result = tex(r"= \tfrac{2}{2}\, b_1 + \tfrac{3}{3}\, b_2 = (2, 0, 1)", size=40, color=GREEN).move_to([3.8, -2.4, 0])
        self.play(m.FadeIn(base))
        self.play(m.FadeIn(formula))
        self.play(m.FadeIn(result))
        self.play(space.turn.animate.set_value(80), run_time=2.6)
        end = words("La proyección es el punto más cercano", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
