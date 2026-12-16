import math
import manimgx as m
from style import Piece, Plane, tex, words, MUTED, DIM, BLUE, TEAL, AMBER, RED, GREEN

U = 3.0
V = 2.5


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-3.4, -1.0), unit=1.05)
        angle = m.ValueTracker(35)
        title = words("El producto escalar mide la sombra", size=36, color=MUTED).to_edge(m.UP, buff=0.5)

        def tip():
            turn = math.radians(angle.get_value())
            return V * math.cos(turn), V * math.sin(turn)

        def product():
            value = U * tip()[0]
            return 0 if abs(value) < 0.05 else value

        def shade():
            value = product()
            return GREEN if value > 0 else RED if value < 0 else AMBER

        ground = m.Line(plane.at(-3, 0), plane.at(3.6, 0), color=DIM, stroke_width=2)
        u = plane.arrow(U, 0, BLUE)
        u_name = tex("u", size=42, color=BLUE).next_to(plane.at(U, 0), m.DOWN, buff=0.25)
        v = m.always_redraw(lambda: plane.arrow(*tip(), TEAL))
        v_name = m.always_redraw(lambda: tex("v", size=42, color=TEAL).move_to(plane.at(tip()[0] * 1.13, tip()[1] * 1.13)))
        drop = m.always_redraw(lambda: m.DashedLine(plane.at(*tip()), plane.at(tip()[0], -0.001), color=MUTED, stroke_width=3))
        shadow = m.always_redraw(lambda: m.Line(plane.at(0, 0), plane.at(tip()[0] + 0.0001, 0), color=shade(), stroke_width=13).set_z_index(3))
        self.play(m.FadeIn(title), m.FadeIn(ground))
        self.play(m.GrowArrow(u), m.FadeIn(u_name))
        self.play(m.FadeIn(v), m.FadeIn(v_name))
        self.play(m.FadeIn(drop), m.FadeIn(shadow))

        formula = tex(r"u \cdot v = \lVert u \rVert \, \lVert v \rVert \cos\theta", size=44).move_to([3.7, 1.7, 0])
        sizes = tex(r"\lVert u \rVert = 3 \quad \lVert v \rVert = 2.5", size=34, color=MUTED).next_to(formula, m.DOWN, buff=0.3)
        number = m.always_redraw(lambda: m.DecimalNumber(product(), num_decimal_places=1, font_size=68, color=shade()).move_to([3.7, -0.2, 0]))
        self.play(m.FadeIn(formula), m.FadeIn(sizes))
        self.play(m.FadeIn(number))
        ahead = words("mismo sentido: positivo", size=32, color=GREEN).move_to([3.7, -1.3, 0])
        self.play(m.FadeIn(ahead))
        self.wait(1.2)
        self.play(m.FadeOut(ahead), angle.animate.set_value(90), run_time=2.6)
        upright = words("perpendiculares: cero", size=32, color=AMBER).move_to([3.7, -1.3, 0])
        self.play(m.FadeIn(upright))
        self.wait(1.4)
        self.play(m.FadeOut(upright), angle.animate.set_value(145), run_time=2.2)
        against = words("sentido contrario: negativo", size=32, color=RED).move_to([3.7, -1.3, 0])
        self.play(m.FadeIn(against))
        self.wait(1.6)
        self.play(m.FadeOut(against), angle.animate.set_value(35), run_time=2.2)
        projection = tex(r"\operatorname{proy}_u v = \frac{u \cdot v}{u \cdot u}\, u", size=44, color=GREEN).move_to([3.7, -1.6, 0])
        end = words("La sombra es la proyección de $v$ sobre $u$", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end), m.FadeIn(projection))
        self.wait(3)
