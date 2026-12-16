import math
import manimgx as m
from style import Piece, tex, words, MUTED, BLUE, GREEN, AMBER, INK

LEFT, LOW = -6.1, -2.5
WIDE, TALL = 1.85, 4.2


def at(v, u):
    return [LEFT + WIDE * v, LOW + TALL * u, 0]


class Room(Piece):
    def construct(self):
        title = words("Un rectángulo partido por una curva", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(at(0, 0), at(2.95, 0), color=MUTED, stroke_width=2), m.Line(at(0, 0), at(0, 1.1), color=MUTED, stroke_width=2),
                        tex("v", size=36, color=MUTED).move_to(at(3.08, 0)), tex("u", size=36, color=MUTED).move_to(at(0, 1.17)))
        curve = m.VMobject(color=INK, stroke_width=5).set_points_as_corners([at(math.exp(k / 60), k / 60) for k in range(61)]).set_z_index(4)
        choice = tex("u = x, \\quad v = e^x", size=44).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(choice))
        self.play(m.Create(curve))
        x = m.ValueTracker(0.25)

        def below():
            t = x.get_value()
            rim = [at(math.exp(t * k / 40), t * k / 40) for k in range(41)]
            return m.Polygon(*rim, at(math.exp(t), 0), color=GREEN, fill_color=GREEN, fill_opacity=0.55, stroke_width=0)

        def beside():
            t = x.get_value()
            rim = [at(math.exp(t * k / 40), t * k / 40) for k in range(41)]
            return m.Polygon(at(0, 0), *rim, at(0, t), color=BLUE, fill_color=BLUE, fill_opacity=0.5, stroke_width=0)

        def frame():
            t = x.get_value()
            return m.Polygon(at(0, 0), at(math.exp(t), 0), at(math.exp(t), t), at(0, t), color=AMBER, stroke_width=4).set_z_index(5)

        box = m.always_redraw(frame)
        dot = m.always_redraw(lambda: m.Dot(at(math.exp(x.get_value()), x.get_value()), radius=0.1, color=AMBER).set_z_index(6))
        whole = words("el rectángulo mide $u \\cdot v$", size=32, color=AMBER).move_to([3.8, 1.3, 0])
        self.play(m.FadeIn(box), m.FadeIn(dot), m.FadeIn(whole))
        self.play(x.animate.set_value(0.7), run_time=1.6)
        green, blue = m.always_redraw(below), m.always_redraw(beside)
        one = words("debajo de la curva: $\\int u\\, dv$", size=32, color=GREEN).move_to([3.8, 0.65, 0])
        two = words("a la izquierda: $\\int v\\, du$", size=32, color=BLUE).move_to([3.8, 0.0, 0])
        self.play(m.FadeIn(green), m.FadeIn(one))
        self.play(m.FadeIn(blue), m.FadeIn(two))
        self.play(x.animate.set_value(0.3), run_time=1.4)
        self.play(x.animate.set_value(1), run_time=2.2)
        law = tex(r"\int u\, dv", "= uv -", r"\int v\, du", size=50).move_to([3.8, -1.0, 0])
        law[0].set_color(GREEN)
        law[2].set_color(BLUE)
        self.play(m.FadeIn(law))
        self.wait(0.8)
        marks = m.VGroup(tex("1", size=34, color=MUTED).next_to(at(0, 1), m.LEFT, buff=0.15), tex("e", size=34, color=MUTED).next_to(at(math.e, 0), m.DOWN, buff=0.15),
                         tex("1", size=34, color=MUTED).next_to(at(1, 0), m.DOWN, buff=0.15))
        values = m.VGroup(tex("1", size=52).move_to(at(2.1, 0.3)), tex("e - 1", size=52).move_to(at(0.75, 0.55))).set_z_index(7)
        example = tex(r"\int_0^1 x e^x\, dx", "= e -", "(e - 1)", "= 1", size=44).move_to([3.8, -2.4, 0])
        example[0].set_color(GREEN)
        example[2].set_color(BLUE)
        self.play(m.FadeIn(marks), m.FadeIn(values), m.FadeIn(example))
        self.wait(0.8)
        end = words("Si un área es difícil, se calcula la otra y se resta", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
