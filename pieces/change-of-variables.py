import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, AMBER, RED, GREEN

RINGS, SPOKES = 6, 16
REACH = 2.55


class Room(Piece):
    def construct(self):
        title = words("Doblar una cuadrícula hasta volverla un disco", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        fold = m.ValueTracker(0)

        def at(r, a):
            s = fold.get_value()
            flat = (-5.6 + 1.65 * r, -2.75 + 0.82 * a)
            turn = (-3.5 + REACH / 2.4 * r * math.cos(a), -0.45 + REACH / 2.4 * r * math.sin(a))
            return [flat[0] + s * (turn[0] - flat[0]), flat[1] + s * (turn[1] - flat[1]), 0]

        def grid():
            lines = m.VGroup()
            for i in range(RINGS + 1):
                r = 2.4 * i / RINGS
                lines.add(m.VMobject(color=BLUE, stroke_width=2).set_points_as_corners([at(r, 2 * math.pi * k / 64) for k in range(65)]))
            for j in range(SPOKES + 1):
                a = 2 * math.pi * j / SPOKES
                lines.add(m.Line(at(0.001, a), at(2.4, a), color=DIM, stroke_width=2))
            return lines

        def tile(i, j, color):
            def draw():
                r0, r1 = 2.4 * i / RINGS, 2.4 * (i + 1) / RINGS
                a0, a1 = 2 * math.pi * j / SPOKES, 2 * math.pi * (j + 1) / SPOKES
                arc = [a0 + (a1 - a0) * k / 8 for k in range(9)]
                edge = [at(r1, a) for a in arc] + [at(r0, a) for a in reversed(arc)]
                return m.Polygon(*edge, color=color, fill_color=color, fill_opacity=0.75, stroke_width=1.5)

            return m.always_redraw(draw)

        mesh = m.always_redraw(grid)
        picked = [tile(0, 2, AMBER), tile(2, 2, AMBER), tile(5, 2, AMBER)]
        across = tex("r", size=34, color=MUTED).move_to([-3.6, -3.1, 0])
        up = tex("\\theta", size=34, color=MUTED).move_to([-5.95, 0.0, 0])
        self.play(m.FadeIn(title), m.FadeIn(mesh), m.FadeIn(across), m.FadeIn(up))
        same = words("tres cuadritos iguales", size=32, color=AMBER).move_to([3.8, 2.0, 0])
        small = tex("dr\\, d\\theta", size=44, color=AMBER).move_to([3.8, 1.3, 0])
        self.play(*[m.FadeIn(p) for p in picked], m.FadeIn(same), m.FadeIn(small))
        self.wait(1.2)
        rules = tex(r"x = r\cos\theta, \quad y = r\sin\theta", size=40).move_to([3.8, 0.4, 0])
        self.play(m.FadeIn(rules), m.FadeOut(across), m.FadeOut(up))
        self.play(fold.animate.set_value(1), run_time=3.4)
        unequal = words("ya no son iguales: los de afuera se estiran más", size=28, color=MUTED).move_to([3.8, -0.25, 0])
        self.play(m.FadeIn(unequal))
        self.wait(1.2)
        stretch = tex(r"\begin{vmatrix} \cos\theta & -r\sin\theta \\ \sin\theta & r\cos\theta \end{vmatrix} = r", size=40).move_to([3.8, -1.2, 0])
        self.play(m.FadeIn(stretch))
        law = tex(r"dx\, dy = r\, dr\, d\theta", size=48, color=GREEN).move_to([3.8, -2.2, 0])
        self.play(m.FadeIn(law))
        self.wait(1.4)
        self.play(m.FadeOut(m.VGroup(same, small, unequal, stretch)), rules.animate.move_to([3.8, 2.0, 0]), law.animate.move_to([3.8, 1.2, 0]))
        hard = tex(r"\iint_{\mathbb{R}^2} e^{-(x^2 + y^2)}\, dx\, dy", size=44).move_to([3.8, 0.1, 0])
        easy = tex(r"= \int_0^{2\pi} \! \int_0^\infty e^{-r^2} r\, dr\, d\theta", size=44).move_to([3.8, -1.4, 0])
        answer = tex(r"= \pi", size=54, color=GREEN).move_to([3.8, -2.7, 0])
        self.play(m.FadeIn(hard))
        self.play(m.FadeIn(easy))
        self.wait(0.6)
        self.play(m.FadeIn(answer))
        end = words("El jacobiano dice cuánto se estira cada pedacito", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
