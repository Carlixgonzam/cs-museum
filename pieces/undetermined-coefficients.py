import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

LEFT, MIDDLE, WIDE, TALL = -6.4, -0.5, 0.56, 0.72


def at(t, y):
    return [LEFT + WIDE * t, MIDDLE + TALL * y, 0]


def steady(t):
    return 2 * math.cos(t) + math.sin(t)


def fading(start):
    one = start - 2
    two = (one - 1) / 2
    return lambda t: math.exp(-t) * (one * math.cos(2 * t) + two * math.sin(2 * t))


def road(f, color, width=5):
    return m.VMobject(color=color, stroke_width=width).set_points_as_corners([at(10 * k / 200, f(10 * k / 200)) for k in range(201)]).set_z_index(3)


class Room(Piece):
    def construct(self):
        title = words("Adivinar la forma y ajustar los números", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(at(0, 0), at(10.2, 0), color=DIM, stroke_width=2), m.Line(at(0, -3.4), at(0, 3.9), color=DIM, stroke_width=2),
                        tex("t", size=32, color=MUTED).move_to(at(10.2, -0.35)))
        rule = tex("y'' + 2y' + 5y =", r"10\cos t", size=46).move_to([3.8, 2.1, 0])
        rule[1].set_color(AMBER)
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(rule))
        guess = tex(r"y_p = A\cos t + B\sin t", size=44, color=AMBER).move_to([3.8, 1.3, 0])
        note = words("la misma forma del lado derecho", size=28, color=MUTED).move_to([3.8, 0.75, 0])
        self.play(m.FadeIn(guess), m.FadeIn(note))
        self.wait(0.6)
        match = tex(r"4A + 2B = 10, \quad 4B - 2A = 0", size=40).move_to([3.8, 0.05, 0])
        found = tex(r"A = 2, \quad B = 1", size=44, color=AMBER).move_to([3.8, -0.6, 0])
        self.play(m.FadeIn(match))
        self.wait(0.5)
        self.play(m.FadeIn(found))
        goal = road(steady, AMBER, 6)
        self.play(m.Create(goal), run_time=2)
        rest = tex(r"y_h = e^{-t}(C_1 \cos 2t + C_2 \sin 2t)", size=40, color=BLUE).move_to([3.8, -1.5, 0])
        dies = words("la homogénea se apaga con el tiempo", size=28, color=MUTED).move_to([3.8, -2.05, 0])
        waves = [road(fading(start), BLUE, 4) for start in (4, 0, -1.5)]
        self.play(m.FadeIn(rest), goal.animate.set_color("#6b6138"), *[m.Create(wave) for wave in waves], run_time=1.8)
        self.play(m.FadeIn(dies))
        self.wait(0.6)
        total = tex("y", "=", "y_h", "+", "y_p", size=52).move_to([3.8, -2.9, 0])
        total[0].set_color(GREEN)
        total[2].set_color(BLUE)
        total[4].set_color(AMBER)
        sums = [road(lambda t, start=start: steady(t) + fading(start)(t), GREEN, 4) for start in (4, 0, -1.5)]
        self.play(m.FadeIn(total), goal.animate.set_color(AMBER), *[m.Transform(wave, whole) for wave, whole in zip(waves, sums)], run_time=2.4)
        self.wait(1.4)
        end = words("Sin importar cómo empiece, termina siguiendo la solución particular", size=34).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
