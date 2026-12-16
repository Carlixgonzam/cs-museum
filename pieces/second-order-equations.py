import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

WALL, REST, TALL = 2.35, -0.6, 1.35
LEFT, WIDE = -5.0, 0.56
SWING = math.sqrt(15) / 2


def free(t):
    return math.cos(2 * t)


def damped(t):
    return math.exp(-t / 2) * (math.cos(SWING * t) + math.sin(SWING * t) / (2 * SWING))


def heavy(t):
    return (4 * math.exp(-t) - math.exp(-4 * t)) / 3


def at(t, y):
    return [LEFT + WIDE * t, REST + TALL * y, 0]


class Room(Piece):
    def construct(self):
        title = words("El mismo resorte con tres frenos distintos", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        spot = -6.1
        roof = m.Line([spot - 0.6, WALL, 0], [spot + 0.6, WALL, 0], color=MUTED, stroke_width=6)
        axes = m.VGroup(m.Line(at(0, 0), at(8.2, 0), color=DIM, stroke_width=2), m.Line(at(0, -1.25), at(0, 1.25), color=DIM, stroke_width=2),
                        tex("t", size=32, color=MUTED).move_to(at(8.5, 0)))
        clock = m.ValueTracker(0)
        law = [free]

        def height():
            return REST + TALL * law[0](clock.get_value())

        def coil():
            low = height() + 0.3
            points = [[spot, WALL, 0], [spot, WALL - 0.2, 0]]
            for k in range(12):
                share = (k + 0.5) / 12
                points.append([spot + (0.24 if k % 2 else -0.24), WALL - 0.2 + share * (low + 0.15 - WALL + 0.2), 0])
            points += [[spot, low + 0.15, 0], [spot, low, 0]]
            return m.VMobject(color=INK, stroke_width=3).set_points_as_corners(points)

        spring = m.always_redraw(coil)
        weight = m.always_redraw(lambda: m.Square(side_length=0.6, color=AMBER, fill_color=AMBER, fill_opacity=0.9, stroke_width=0).move_to([spot, height(), 0]))
        rule = tex("y'' + b\\,y' + 4y = 0", size=46).move_to([3.8, 2.1, 0])
        guess = tex(r"y = e^{rt} \ \Rightarrow \ r^2 + b\,r + 4 = 0", size=40, color=MUTED).move_to([3.8, 1.35, 0])
        self.play(m.FadeIn(title), m.FadeIn(roof), m.FadeIn(axes), m.FadeIn(spring), m.FadeIn(weight), m.FadeIn(rule))
        self.play(m.FadeIn(guess))
        self.wait(0.4)
        cases = ((free, BLUE, "b = 0: \\quad r = \\pm 2i", "oscila para siempre", 0.35),
                 (damped, GREEN, "b = 1: \\quad r = -\\tfrac{1}{2} \\pm \\tfrac{\\sqrt{15}}{2}\\, i", "oscila y se apaga", -0.85),
                 (heavy, RED, "b = 5: \\quad r = -1, \\ -4", "vuelve sin oscilar", -2.05))
        for k, (motion, color, roots, effect, level) in enumerate(cases):
            if k:
                law[0] = motion
                clock.set_value(0)
            trail = m.always_redraw(lambda motion=motion, color=color: m.VMobject(color=color, stroke_width=5).set_points_as_corners(
                [at(max(clock.get_value(), 0.01) * j / 160, motion(max(clock.get_value(), 0.01) * j / 160)) for j in range(161)]).set_z_index(3))
            pen = m.always_redraw(lambda color=color: m.DashedLine([spot + 0.3, height(), 0], [at(clock.get_value(), 0)[0], height(), 0], color=DIM, stroke_width=2))
            first = tex(roots, size=40, color=color).move_to([3.8, level, 0])
            second = words(effect, size=28, color=MUTED).move_to([3.8, level - 0.55, 0])
            self.play(m.FadeIn(trail), m.FadeIn(pen), m.FadeIn(first), m.FadeIn(second), run_time=0.6)
            self.play(clock.animate.set_value(8), run_time=4.2, rate_func=m.linear)
            trail.clear_updaters()
            self.play(m.FadeOut(pen), run_time=0.2)
        self.wait(0.5)
        end = words("Las raíces del polinomio dicen cómo se mueve", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
