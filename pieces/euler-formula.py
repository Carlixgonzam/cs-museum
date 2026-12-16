import math
import manimgx as m
from style import Piece, Plane, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

STEP = 2 * math.pi / 5


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-3.5, -0.45), unit=2.15)
        title = words("Un número que da vueltas", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(plane.at(-1.35, 0), plane.at(1.35, 0), color=DIM, stroke_width=2), m.Line(plane.at(0, -1.25), plane.at(0, 1.25), color=DIM, stroke_width=2),
                        tex("1", size=32, color=MUTED).move_to(plane.at(1.12, -0.12)), tex("i", size=32, color=MUTED).move_to(plane.at(-0.1, 1.14)))
        circle = m.Circle(radius=2.15, color=MUTED, stroke_width=3).move_to(plane.at(0, 0))
        turn = m.ValueTracker(0.02)

        def spot():
            a = turn.get_value()
            return math.cos(a), math.sin(a)

        ray = m.always_redraw(lambda: m.Line(plane.at(0, 0), plane.at(*spot()), color=AMBER, stroke_width=6).set_z_index(3))
        dot = m.always_redraw(lambda: m.Dot(plane.at(*spot()), radius=0.11, color=AMBER).set_z_index(5))
        flat = m.always_redraw(lambda: m.Line(plane.at(0, 0), plane.at(spot()[0], 0), color=BLUE, stroke_width=7).set_z_index(2))
        rise = m.always_redraw(lambda: m.Line(plane.at(spot()[0], 0), plane.at(*spot()), color=RED, stroke_width=7).set_z_index(2))
        wedge = m.always_redraw(lambda: m.Arc(radius=0.5, start_angle=0, angle=turn.get_value(), arc_center=plane.at(0, 0), color=INK, stroke_width=3))
        rule = tex(r"e^{i\theta}", "=", r"\cos\theta", r"+ i\,", r"\sin\theta", size=52).move_to([3.8, 2.0, 0])
        rule[0].set_color(AMBER)
        rule[2].set_color(BLUE)
        rule[4].set_color(RED)
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(circle))
        self.play(*[m.FadeIn(part) for part in (ray, dot, flat, rise, wedge, rule)])
        self.play(turn.animate.set_value(math.pi / 3), run_time=1.8)
        self.wait(0.6)
        self.play(turn.animate.set_value(math.pi), run_time=2.4)
        half = tex(r"e^{i\pi} = -1", size=48).move_to([3.8, 1.0, 0])
        self.play(m.FadeIn(half))
        self.wait(1)
        self.play(*[m.FadeOut(part) for part in (ray, flat, rise, wedge, dot)])

        times = tex(r"e^{i\alpha} \cdot e^{i\beta} = e^{i(\alpha + \beta)}", size=44).move_to([3.8, 0.0, 0])
        say = words("multiplicar es sumar ángulos", size=30, color=MUTED).move_to([3.8, -0.6, 0])
        self.play(m.FadeIn(times), m.FadeIn(say))
        names = ["1", "w", "w^2", "w^3", "w^4"]
        corners = [(math.cos(STEP * k), math.sin(STEP * k)) for k in range(5)]
        dots = [m.Dot(plane.at(*c), radius=0.11, color=GREEN).set_z_index(5) for c in corners]
        tags = [tex(name, size=38, color=GREEN).move_to(plane.at(1.24 * c[0], 1.2 * c[1] + (0.13 if k == 0 else 0))) for k, (name, c) in enumerate(zip(names, corners))]
        angle = words("$w$ gira 72 grados", size=30, color=GREEN).move_to([3.8, -1.4, 0])
        self.play(m.FadeIn(dots[0]), m.FadeIn(tags[0]), m.FadeIn(angle), m.FadeOut(axes[2]))
        for k in range(5):
            hop = m.CurvedArrow(plane.at(*[0.93 * c for c in corners[k]]), plane.at(*[0.93 * c for c in corners[(k + 1) % 5]]), angle=STEP, color=AMBER,
                                stroke_width=4, tip_length=0.18)
            extra = [m.FadeIn(dots[k + 1]), m.FadeIn(tags[k + 1])] if k < 4 else []
            self.play(m.Create(hop), *extra, run_time=0.8)
        shape = m.Polygon(*[plane.at(*c) for c in corners], color=GREEN, stroke_width=3, fill_color=GREEN, fill_opacity=0.15)
        roots = tex(r"w^5 = 1, \quad w = e^{2\pi i / 5}", size=44, color=GREEN).move_to([3.8, -2.2, 0])
        self.play(m.FadeIn(shape), m.FadeIn(roots))
        self.wait(0.8)
        end = words("Las raíces de la unidad son los vértices de un polígono regular", size=34).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
