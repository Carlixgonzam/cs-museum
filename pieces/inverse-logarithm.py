import math
import manimgx as m
from style import Piece, Plane, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-5.0, -1.55), unit=0.78)
        at = plane.at
        title = words("Deshacer lo que hizo la función", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(at(-2, 0), at(6.6, 0), color=MUTED, stroke_width=2), m.Line(at(0, -2), at(0, 5.2), color=MUTED, stroke_width=2))
        rise = m.VMobject(color=BLUE, stroke_width=6).set_points_as_corners([at(x, math.exp(x)) for x in [-2 + 3.62 * k / 140 for k in range(141)]]).set_z_index(3)
        bend = m.VMobject(color=GREEN, stroke_width=6).set_points_as_corners([at(math.exp(x), x) for x in [-2 + 3.87 * k / 140 for k in range(141)]]).set_z_index(3)
        mirror = m.DashedLine(at(-2, -2), at(5, 5), color=MUTED, stroke_width=2)
        one = tex("y = e^x", size=48, color=BLUE).move_to([2.5, 2.0, 0])
        two = tex(r"y = \ln x", size=48, color=GREEN).move_to([5.2, 2.0, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(one))
        self.play(m.Create(rise), run_time=1.2)
        swap = words("cambiar $x$ por $y$ es reflejar en la diagonal", size=28, color=MUTED).move_to([3.8, 1.3, 0])
        self.play(m.Create(mirror), m.FadeIn(swap))
        shadow = rise.copy()
        self.play(m.Transform(shadow, bend), m.FadeIn(two), run_time=2)
        t = m.ValueTracker(-1)
        now = t.get_value
        pair = [m.always_redraw(lambda: m.Dot(at(now(), math.exp(now())), radius=0.1, color=INK).set_z_index(6)), m.always_redraw(lambda: m.Dot(at(math.exp(now()), now()), radius=0.1, color=INK).set_z_index(6))]
        tie = m.always_redraw(lambda: m.Line(at(now(), math.exp(now())), at(math.exp(now()), now()), color=AMBER, stroke_width=3))
        here = m.always_redraw(lambda: tex(f"({now():.1f},\\ {math.exp(now()):.1f})", size=40, color=BLUE).move_to([2.4, 0.6, 0]))
        there = m.always_redraw(lambda: tex(f"({math.exp(now()):.1f},\\ {now():.1f})", size=40, color=GREEN).move_to([5.2, 0.6, 0]))
        self.play(*[m.FadeIn(part) for part in (*pair, tie, here, there)])
        self.play(t.animate.set_value(1.5), run_time=3.2)
        undo = tex(r"\ln(e^x) = x, \qquad e^{\ln x} = x", size=42).move_to([3.8, -0.15, 0])
        self.play(m.FadeIn(undo))
        self.wait(0.8)
        self.play(*[m.FadeOut(part) for part in (*pair, tie, rise, mirror)], run_time=0.6)
        heights = [(2, AMBER), (3, RED), (6, INK)]
        for value, color in heights[:2]:
            stem = m.Line(at(value, 0), at(value, math.log(value)), color=color, stroke_width=10).set_z_index(4)
            self.play(m.FadeIn(stem), m.FadeIn(tex(str(value), size=30, color=color).move_to(at(value, -0.4))), run_time=0.5)
        copies = [m.Line(at(value, 0), at(value, math.log(value)), color=color, stroke_width=10).set_z_index(5) for value, color in heights[:2]]
        tops = [m.Line(at(6, 0), at(6, math.log(2)), color=AMBER, stroke_width=10).set_z_index(5), m.Line(at(6, math.log(2)), at(6, math.log(6)), color=RED, stroke_width=10).set_z_index(5)]
        tag = tex("6", size=30).move_to(at(6, -0.4))
        self.play(m.Transform(copies[0], tops[0]), m.Transform(copies[1], tops[1]), m.FadeIn(tag), run_time=1.6)
        law = tex(r"\ln 2", "+", r"\ln 3", "=", r"\ln 6", size=46).move_to([3.8, -1.2, 0])
        law[0].set_color(AMBER)
        law[2].set_color(RED)
        self.play(m.FadeIn(law))
        whole = tex(r"\ln(ab) = \ln a + \ln b", size=46, color=GREEN).move_to([3.8, -2.1, 0])
        old = words("con esto Napier volvió sumas las multiplicaciones", size=27, color=MUTED).move_to([3.8, -2.8, 0])
        self.play(m.FadeIn(whole))
        self.play(m.FadeIn(old))
        self.wait(1.2)
        end = words("El logaritmo deshace la exponencial y convierte productos en sumas", size=34).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
