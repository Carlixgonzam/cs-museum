import manimgx as m
from style import Piece, Space, grow, tex, words, MUTED, BLUE, TEAL, AMBER, RED, GREEN

N = (1, 2, 2)
P = (3, 0, 0)
Q = (2, 2, 3)
FOOT = (1, 0, 1)


def on_plane(s, t):
    return tuple(f + s * a + t * b for f, a, b in zip(FOOT, (2, -2, 1), (2, 1, -2)))


class Room(Piece):
    def construct(self):
        space = Space(center=(-4.3, -0.7), unit=0.95, turn=-30)
        title = words("¿Qué tan lejos queda un punto de un plano?", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(space.floor(2), space.axes(reach=2.4, height=2.6))
        sheet = space.patch([on_plane(*c) for c in ((-0.6, -0.7), (0.8, -0.7), (0.8, 0.9), (-0.6, 0.9))], BLUE, 0.35)
        corner = space.dot(P, AMBER, 0.09, layer=5)
        corner_name = space.label("P", P, shift=(0.05, -0.32), color=AMBER)
        tip = tuple(p + 0.4 * n for p, n in zip(P, N))
        normal = space.arrow(tip, TEAL, start=P, layer=4)
        normal_name = space.label("n", tip, shift=(0.28, 0.05), color=TEAL)
        self.play(m.FadeIn(title), m.FadeIn(axes))
        self.play(m.FadeIn(corner), m.FadeIn(corner_name))
        self.add(normal)
        self.play(normal.grown.animate.set_value(1), m.FadeIn(normal_name))
        self.play(m.FadeIn(sheet))
        given = tex("P = (3, 0, 0)", "\\quad", "n = (1, 2, 2)", size=38).move_to([3.8, 2.1, 0])
        given[0].set_color(AMBER)
        given[2].set_color(TEAL)
        equation = tex(r"n \cdot (X - P) = 0", size=42).move_to([3.8, 1.3, 0])
        plain = tex("x + 2y + 2z = 3", size=42, color=BLUE).move_to([3.8, 0.6, 0])
        self.play(m.FadeIn(given))
        self.play(m.FadeIn(equation))
        self.play(m.FadeIn(plain))
        self.play(space.turn.animate.set_value(-5), run_time=2.4)

        far = space.dot(Q, RED, 0.1, layer=5)
        far_name = space.label("Q", Q, shift=(0.3, 0.12), color=RED)
        v = space.arrow(Q, RED, start=P, layer=4)
        step = tex("Q - P = (-1, 2, 3)", size=40, color=RED).move_to([3.8, -0.35, 0])
        self.play(m.FadeIn(far), m.FadeIn(far_name))
        self.add(v)
        self.play(v.grown.animate.set_value(1), m.FadeIn(step))
        self.wait(0.6)
        drop = space.line(Q, FOOT, GREEN, 7, layer=4)
        back = space.dashes(P, FOOT, MUTED, 3, layer=3)
        square = space.square_corner(tuple(p - f for p, f in zip(P, FOOT)), N, at=FOOT, layer=4)
        self.play(m.FadeIn(drop), m.FadeIn(back), m.FadeIn(square))
        shadow = words("la parte de $Q - P$ que va en la dirección de $n$", size=28, color=MUTED).move_to([3.8, -1.05, 0])
        self.play(m.FadeIn(shadow))
        self.play(space.turn.animate.set_value(-18), run_time=2.6)
        result = tex(r"\frac{\lvert (Q - P) \cdot n \rvert}{\lVert n \rVert} = \frac{-1 + 4 + 6}{3} = 3", size=38, color=GREEN).move_to([3.8, -2.2, 0])
        self.play(m.FadeIn(result))
        end = words("La distancia se mide en la dirección de la normal", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
