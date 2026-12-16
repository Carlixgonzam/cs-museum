import manimgx as m
from style import Piece, Plane, tex, words, MUTED, DIM, BLUE, TEAL, AMBER, GREEN

STEPS = [-1.5, -1, -0.5, 0, 0.5, 1]


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-4.0, -0.9), unit=0.95)
        title = words("Dos sistemas con la misma matriz", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(
            m.Line(plane.at(-3, 0), plane.at(4.4, 0), color=DIM, stroke_width=2),
            m.Line(plane.at(0, -2.5), plane.at(0, 3.6), color=DIM, stroke_width=2),
        )
        zero = m.Line(plane.at(-3, 1.5), plane.at(3, -1.5), color=BLUE, stroke_width=5)
        zero_name = tex("x + 2y = 0", size=44, color=BLUE).move_to([3.8, 1.9, 0])
        origin = m.Dot(plane.at(0, 0), radius=0.1, color=BLUE).set_z_index(3)
        self.play(m.FadeIn(title), m.FadeIn(axes))
        self.play(m.Create(zero), m.FadeIn(zero_name), m.FadeIn(origin))
        passes = words("pasa por el origen: siempre está la solución cero", size=28, color=MUTED).next_to(zero_name, m.DOWN, buff=0.25)
        self.play(m.FadeIn(passes))
        self.wait(1.3)

        full = m.Line(plane.at(-1, 2.5), plane.at(4.4, -0.2), color=TEAL, stroke_width=5)
        full_name = tex("x + 2y = 4", size=44, color=TEAL).move_to([3.8, 0.5, 0])
        one = m.Dot(plane.at(2, 1), radius=0.12, color=AMBER).set_z_index(4)
        one_name = tex("(2, 1)", size=36, color=AMBER).next_to(one, m.UR, buff=0.12).set_z_index(4)
        self.play(m.Create(full), m.FadeIn(full_name))
        self.play(m.GrowFromCenter(one), m.FadeIn(one_name))
        self.wait(0.8)

        shift = plane.arrow(2, 1, AMBER).set_z_index(2)
        self.play(m.GrowArrow(shift))
        dots = m.VGroup(*[m.Dot(plane.at(2 * t, -t), radius=0.08, color=BLUE) for t in STEPS]).set_z_index(3)
        self.play(m.FadeIn(dots))
        arrows = m.VGroup(*[plane.arrow(2 * t + 2, -t + 1, AMBER, start=(2 * t, -t), width=4) for t in STEPS if t])
        moved = m.VGroup(*[m.Dot(plane.at(2 * t + 2, -t + 1), radius=0.08, color=TEAL) for t in STEPS]).set_z_index(3)
        self.play(m.LaggedStart(*[m.GrowArrow(a) for a in arrows], lag_ratio=0.15), run_time=2)
        self.play(m.TransformFromCopy(dots, moved), run_time=1.4)
        self.wait(1)
        rule = tex("(x, y) =", "(2, 1)", "+", "t\\,(2, -1)", size=44).move_to([3.8, -0.9, 0])
        rule[1].set_color(AMBER)
        rule[3].set_color(BLUE)
        one_word = words("una solución", size=28, color=AMBER)
        all_words = words("más todas las de $Ax = 0$", size=28, color=BLUE)
        notes = m.VGroup(one_word, all_words).arrange(m.RIGHT, buff=0.3).next_to(rule, m.DOWN, buff=0.3)
        self.play(m.FadeIn(rule))
        self.play(m.FadeIn(notes))
        end = words("Las soluciones de $Ax = b$ son las de $Ax = 0$, corridas", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
