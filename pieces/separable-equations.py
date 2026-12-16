import math
import manimgx as m
from style import Piece, Plane, blend, tex, words, MUTED, DIM, DEEP, TEAL, BLUE, GREEN, AMBER, RED, INK


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-3.5, -0.45), unit=0.95)
        title = words("Seguir las pendientes hasta cerrar una curva", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(plane.at(-3, 0), plane.at(3, 0), color=MUTED, stroke_width=2), m.Line(plane.at(0, -3), plane.at(0, 3), color=MUTED, stroke_width=2))
        marks = m.VGroup()
        for i in range(13):
            for j in range(13):
                x, y = -2.75 + i * 5.5 / 12, -2.75 + j * 5.5 / 12
                size = math.hypot(x, y)
                if size < 0.1:
                    continue
                dx, dy = -0.15 * y / size, 0.15 * x / size
                marks.add(m.Line(plane.at(x - dx, y - dy), plane.at(x + dx, y + dy), color=blend((DEEP, TEAL), size / 3.9), stroke_width=3))
        rule = tex("y' = -\\frac{x}{y}", size=48).move_to([3.8, 1.9, 0])
        note = words("en cada punto, la ecuación da una pendiente", size=28, color=MUTED).move_to([3.8, 1.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(rule))
        self.play(m.LaggedStart(*[m.FadeIn(mark) for mark in marks], lag_ratio=0.01), m.FadeIn(note), run_time=1.8)
        self.wait(0.6)
        apart = tex(r"y\, dy", "=", r"-x\, dx", size=48).move_to([3.8, 0.2, 0])
        apart[0].set_color(AMBER)
        apart[2].set_color(BLUE)
        each = words("cada variable a su lado", size=28, color=MUTED).move_to([3.8, -0.35, 0])
        self.play(m.FadeIn(apart), m.FadeIn(each))
        self.wait(0.6)
        whole = tex(r"\frac{y^2}{2}", "=", r"-\frac{x^2}{2}", "+ K", size=44).move_to([3.8, -1.2, 0])
        whole[0].set_color(AMBER)
        whole[2].set_color(BLUE)
        self.play(m.FadeIn(whole))
        circle = tex("x^2 + y^2 = C", size=48, color=GREEN).move_to([3.8, -2.2, 0])
        self.play(m.FadeIn(circle))
        turn = m.ValueTracker(0.001)

        def walked():
            a = turn.get_value()
            return m.Arc(radius=0.95 * 2, start_angle=math.pi / 2, angle=-a, arc_center=plane.at(0, 0), color=GREEN, stroke_width=6).set_z_index(3)

        def here():
            a = math.pi / 2 - turn.get_value()
            return 2 * math.cos(a), 2 * math.sin(a)

        path = m.always_redraw(walked)
        dot = m.always_redraw(lambda: m.Dot(plane.at(*here()), radius=0.11, color=INK).set_z_index(6))
        ray = m.always_redraw(lambda: m.Line(plane.at(0, 0), plane.at(*here()), color=DIM, stroke_width=3).set_z_index(2))
        self.play(m.FadeIn(path), m.FadeIn(dot), m.FadeIn(ray))
        self.play(turn.animate.set_value(2 * math.pi - 0.001), run_time=4, rate_func=m.linear)
        self.play(m.FadeOut(ray), run_time=0.4)
        rings = [m.Circle(radius=0.95 * r, color=GREEN, stroke_width=3).move_to(plane.at(0, 0)) for r in (0.7, 1.35, 2.65)]
        self.play(*[m.Create(ring) for ring in rings], run_time=1.4)
        one = tex(r"y(0) = 2 \ \Rightarrow \ C = 4", size=42).move_to([3.8, -3.0, 0])
        self.play(m.FadeIn(one))
        self.wait(0.6)
        end = words("Si las variables se pueden separar, basta integrar cada lado", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
