import manimgx as m
from style import Piece, Plane, tex, words, MUTED, DIM, BLUE, TEAL, AMBER, RED, GREEN


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-3.5, -0.8), unit=1.0)
        title = words("Los polinomios también se suman como vectores", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(
            m.Line(plane.at(-2.6, 0), plane.at(2.6, 0), color=DIM, stroke_width=2),
            m.Line(plane.at(0, -2.4), plane.at(0, 3.2), color=DIM, stroke_width=2),
        )

        def p(x):
            return x * x - 1

        def q(x):
            return x

        def curve(f, low, high, color):
            return m.ParametricFunction(lambda t: plane.at(t, f(t)), t_range=[low, high, 0.02], color=color, stroke_width=5)

        first = curve(p, -2, 2, BLUE)
        second = curve(q, -2.2, 2.4, TEAL)
        total = curve(lambda x: p(x) + q(x), -2.4, 1.55, AMBER)
        lines = [
            (tex("p = -1 + x^2", size=42, color=BLUE), tex("(-1, 0, 1)", size=42, color=BLUE)),
            (tex("q = x", size=42, color=TEAL), tex("(0, 1, 0)", size=42, color=TEAL)),
            (tex("p + q = -1 + x + x^2", size=42, color=AMBER), tex("(-1, 1, 1)", size=42, color=AMBER)),
        ]
        for k, (left, right) in enumerate(lines):
            left.move_to([2.2, 1.8 - 0.85 * k, 0])
            right.move_to([5.7, 1.8 - 0.85 * k, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes))
        self.play(m.Create(first), m.FadeIn(lines[0][0]), run_time=1.2)
        self.play(m.Create(second), m.FadeIn(lines[1][0]), run_time=1.2)
        sticks = m.VGroup()
        for x in (-1.5, -1, -0.5, 0.5, 1, 1.5):
            sticks.add(plane.arrow(x, p(x) + q(x), TEAL, start=(x, p(x)), width=4))
        self.play(m.LaggedStart(*[m.GrowArrow(s) for s in sticks], lag_ratio=0.2), run_time=1.8)
        self.play(m.Create(total), m.FadeIn(lines[2][0]), run_time=1.6)
        self.wait(0.8)
        self.play(*[m.FadeIn(right) for _, right in lines])
        note = words("con los coeficientes, es sumar en $\\mathbb{R}^3$", size=30, color=MUTED).move_to([3.9, -0.9, 0])
        self.play(m.FadeIn(note))
        self.wait(1.8)

        graph = m.VGroup(first, second, total, sticks, note, *[part for row in lines for part in row])
        question = words("¿Cuándo un pedazo del espacio es un subespacio?", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(graph), m.FadeOut(title), m.FadeIn(question))
        good = m.Line(plane.at(-2.6, -1.3), plane.at(2.6, 1.3), color=GREEN, stroke_width=5)
        u = plane.arrow(0.8, 0.4, BLUE).set_z_index(3)
        v = plane.arrow(2.2, 1.1, TEAL, start=(0.8, 0.4)).set_z_index(3)
        inside = words("pasa por cero: la suma se queda adentro", size=30, color=GREEN).move_to([3.7, 1.2, 0])
        self.play(m.Create(good))
        self.play(m.GrowArrow(u))
        self.play(m.GrowArrow(v), m.FadeIn(inside))
        self.wait(1.2)
        self.play(m.FadeOut(u), m.FadeOut(v), good.animate.set_opacity(0.35))
        bad = m.Line(plane.at(-2.6, -0.1), plane.at(2.6, 2.5), color=RED, stroke_width=5)
        w1 = plane.arrow(-1, 0.7, BLUE).set_z_index(3)
        w2 = plane.arrow(1, 1.7, TEAL).set_z_index(3)
        out = plane.arrow(0, 2.4, AMBER).set_z_index(3)
        guides = m.VGroup(
            m.DashedLine(plane.at(-1, 0.7), plane.at(0, 2.4), color=MUTED, stroke_width=2),
            m.DashedLine(plane.at(1, 1.7), plane.at(0, 2.4), color=MUTED, stroke_width=2),
        )
        outside = words("no pasa por cero: la suma se sale", size=30, color=RED).move_to([3.7, 0.3, 0])
        self.play(m.Create(bad))
        self.play(m.GrowArrow(w1), m.GrowArrow(w2))
        self.play(m.Create(guides), m.GrowArrow(out), m.FadeIn(outside))
        self.wait(1.2)
        end = words("Un subespacio tiene al cero, y sumar o escalar no lo saca de ahí", size=34).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(question), m.FadeIn(end))
        self.wait(3)
