import manimgx as m
from style import Piece, Plane, tex, words, MUTED, BLUE, TEAL, AMBER, RED, GREEN


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-5.2, -2.5), unit=0.95)
        title = words("Cada ecuación es una recta", size=36, color=MUTED).to_edge(m.UP, buff=0.55)
        axes = m.VGroup(
            m.Line(plane.at(-0.8, 0), plane.at(5.6, 0), color=MUTED, stroke_width=2),
            m.Line(plane.at(0, -0.8), plane.at(0, 5), color=MUTED, stroke_width=2),
        )
        self.play(m.FadeIn(title), m.Create(axes))

        first = m.Line(plane.at(-0.6, 4.6), plane.at(4.6, -0.6), color=BLUE, stroke_width=5)
        second = m.Line(plane.at(1.4, -0.6), plane.at(5.5, 3.5), color=TEAL, stroke_width=5)
        top = tex("x + y = 4", size=46, color=BLUE).move_to([3.6, 1.3, 0])
        bottom = tex("x - y = 2", size=46, color=TEAL).next_to(top, m.DOWN, buff=0.35, aligned_edge=m.LEFT)
        self.play(m.Create(first), m.FadeIn(top), run_time=1.3)
        self.play(m.Create(second), m.FadeIn(bottom), run_time=1.3)
        dot = m.Dot(plane.at(3, 1), radius=0.12, color=AMBER)
        point = tex("(3, 1)", size=40, color=AMBER).next_to(dot, m.RIGHT, buff=0.3)
        verdict = words("se cortan: una solución", size=34, color=GREEN).move_to([3.6, -1.1, 0])
        self.play(m.GrowFromCenter(dot), m.FadeIn(point), m.FadeIn(verdict))
        self.wait(2)

        parallel = m.Line(plane.at(-0.6, 2.6), plane.at(2.6, -0.6), color=TEAL, stroke_width=5)
        bottom_parallel = tex("x + y = 2", size=46, color=TEAL).move_to(bottom, aligned_edge=m.LEFT)
        none = words("paralelas: ninguna solución", size=34, color=RED).move_to(verdict)
        self.play(m.FadeOut(dot), m.FadeOut(point), m.FadeOut(verdict))
        self.play(m.Transform(second, parallel), m.FadeOut(bottom), m.FadeIn(bottom_parallel), run_time=1.6)
        self.play(m.FadeIn(none))
        self.wait(2)

        same = m.Line(plane.at(-0.6, 4.6), plane.at(4.6, -0.6), color=AMBER, stroke_width=5)
        bottom_same = tex("2x + 2y = 8", size=46, color=TEAL).move_to(bottom, aligned_edge=m.LEFT)
        many = words("la misma recta: infinitas soluciones", size=34, color=AMBER).move_to(verdict)
        self.play(m.FadeOut(none))
        self.play(m.Transform(second, same), m.FadeOut(bottom_parallel), m.FadeIn(bottom_same), run_time=1.6)
        self.play(m.FadeIn(many))
        self.wait(2)

        rule = words("Una, ninguna o infinitas. No hay otra posibilidad.", size=36).to_edge(m.UP, buff=0.55)
        self.play(m.FadeOut(title), m.FadeIn(rule))
        self.wait(3)
