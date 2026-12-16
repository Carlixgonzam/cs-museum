import math
import manimgx as m
from style import Piece, Plane, tex, words, MUTED, AMBER, GREEN


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-3.4, -0.4), unit=1.0)
        title = words("Una flecha en cada punto", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        self.play(m.FadeIn(title))
        worlds = [
            (lambda x, y: (-y, x), lambda p, t: (p[0] * math.cos(t) - p[1] * math.sin(t), p[0] * math.sin(t) + p[1] * math.cos(t)),
             [(0.7, 0), (-1.4, 0), (0, 2.1)], 2 * math.pi, "F(x, y) = (-y,\\, x)", r"c(t) = (r\cos t,\; r\sin t)", "las líneas de flujo son círculos"),
            (lambda x, y: (x, -y), lambda p, t: (p[0] * math.exp(t), p[1] * math.exp(-t)),
             [(0.25, 2.3), (-0.25, 2.3), (0.25, -2.3), (-0.25, -2.3), (0.08, 1.4), (-0.08, -1.4)], 2.3, "F(x, y) = (x,\\, -y)", r"c(t) = (a e^{t},\; b e^{-t})", "ahora son hipérbolas"),
        ]
        for k, (flow, move, starts, long, rule, path, note) in enumerate(worlds):
            arrows = plane.field(flow, 2.5, 2.5, step=0.5, stretch=0.42)
            formula = tex(rule, size=46).move_to([3.8, 1.8, 0])
            self.play(m.FadeIn(arrows), m.FadeIn(formula))
            self.wait(0.8)
            now = m.ValueTracker(0.001)

            def follow(start, now=now, move=move):
                trail = m.always_redraw(lambda: m.VMobject(color=AMBER, stroke_width=5).set_points_as_corners(
                    [plane.at(*move(start, now.get_value() * j / 60)) for j in range(61)]).set_z_index(3))
                dot = m.always_redraw(lambda: m.Dot(plane.at(*move(start, now.get_value())), radius=0.09, color=AMBER).set_z_index(4))
                return trail, dot

            runners = [part for start in starts for part in follow(start)]
            drop = words("se suelta un punto y sigue las flechas", size=30, color=MUTED).move_to([3.8, 0.9, 0])
            self.play(*[m.FadeIn(r) for r in runners], *([m.FadeIn(drop)] if k == 0 else []))
            self.play(now.animate.set_value(long), run_time=4.2, rate_func=m.linear)
            answer = tex(path, size=42, color=AMBER).move_to([3.8, 0.0, 0])
            shape = words(note, size=30, color=MUTED).move_to([3.8, -0.7, 0])
            self.play(m.FadeIn(answer), m.FadeIn(shape))
            if k == 0:
                law = tex("c'(t) = F(c(t))", size=50, color=GREEN).move_to([3.8, -1.9, 0])
                self.play(m.FadeIn(law))
                self.wait(1.4)
                self.play(m.FadeOut(arrows), *[m.FadeOut(r) for r in runners], m.FadeOut(formula), m.FadeOut(answer), m.FadeOut(shape))
            else:
                slope = tex(r"F = \nabla \left( \tfrac{x^2 - y^2}{2} \right)", size=40).move_to([3.8, -2.9, 0])
                self.play(m.FadeIn(slope))
                self.wait(0.6)
        end = words("Una línea de flujo siempre va por donde dice el campo", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
