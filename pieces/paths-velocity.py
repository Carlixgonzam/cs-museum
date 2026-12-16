import math
import manimgx as m
from style import Piece, Space, tex, words, MUTED, BLUE, TEAL, AMBER, GREEN, RED


def c(t):
    return 1.2 * math.cos(t), 1.2 * math.sin(t), t / 2


def speed(t):
    return -1.2 * math.sin(t), 1.2 * math.cos(t), 0.5


class Room(Piece):
    def construct(self):
        space = Space(center=(-3.6, -1.5), unit=1.15, turn=20, tilt=42)
        title = words("¿Hacia dónde va, y qué tan rápido?", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        formula = tex(r"c(t) = \left(\tfrac{6}{5}\cos t,\; \tfrac{6}{5}\sin t,\; \tfrac{t}{2}\right)", size=40).move_to([3.8, 2.1, 0])
        axes = m.VGroup(space.floor(2), space.axes(reach=2, height=3.8))
        now = m.ValueTracker(0)
        road = space.curve(c, 0, 2.2 * math.pi, MUTED, width=2, layer=1, steps=110)
        trail = space.live(lambda: m.VMobject(color=BLUE, stroke_width=6).set_points_as_corners(
            [space.at(c(now.get_value() * k / 70 + 0.0001 * k)) for k in range(71)]), 2)
        spot = space.live(lambda: m.Dot(space.at(c(now.get_value())), radius=0.11, color=AMBER), 5)
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(formula))
        self.play(m.FadeIn(road), m.FadeIn(trail), m.FadeIn(spot))
        self.play(now.animate.set_value(1.2), run_time=1.8)

        gap = m.ValueTracker(1.6)

        def chord():
            h = gap.get_value()
            here, there = c(1.2), c(1.2 + h)
            return space.pointer(here, [a + (b - a) / h for a, b in zip(here, there)], RED)

        def bridge():
            return space.segment(c(1.2), c(1.2 + gap.get_value()), MUTED, 3)

        ahead = space.live(lambda: m.Dot(space.at(c(1.2 + gap.get_value())), radius=0.08, color=RED), 5)
        arrow, link = space.live(chord, 4), space.live(bridge, 3)
        quotient = tex(r"\frac{c(t + h) - c(t)}{h}", size=42, color=RED).move_to([3.1, 0.9, 0])
        size = m.always_redraw(lambda: m.VGroup(
            tex("h =", size=38, color=RED), m.DecimalNumber(gap.get_value(), num_decimal_places=2, font_size=38, color=RED)
        ).arrange(m.RIGHT, buff=0.15).move_to([5.6, 0.9, 0]))
        self.play(m.FadeIn(ahead), m.FadeIn(link), m.FadeIn(arrow), m.FadeIn(quotient), m.FadeIn(size))
        self.wait(0.6)
        self.play(gap.animate.set_value(0.01), run_time=3)
        velocity = tex(r"c'(t) = \left(-\tfrac{6}{5}\sin t,\; \tfrac{6}{5}\cos t,\; \tfrac{1}{2}\right)", size=40, color=GREEN).move_to([3.8, -0.4, 0])

        def flying():
            t = now.get_value()
            return space.pointer(c(t), [a + b for a, b in zip(c(t), speed(t))], GREEN, 7)

        moving = space.live(flying, 4)
        self.play(m.FadeOut(arrow), m.FadeOut(link), m.FadeOut(ahead), m.FadeIn(moving), m.FadeIn(velocity))
        self.play(now.animate.set_value(2 * math.pi), run_time=5, rate_func=m.linear)
        norm = tex(r"\lVert c'(t) \rVert = \sqrt{\tfrac{36}{25} + \tfrac{1}{4}} = 1.3", size=42).move_to([3.8, -1.5, 0])
        steady = words("la flecha gira, pero siempre mide 1.3", size=28, color=MUTED).move_to([3.8, -2.4, 0])
        self.play(m.FadeIn(norm), m.FadeIn(steady))
        self.play(space.turn.animate.set_value(50), run_time=2.4)
        end = words("La velocidad es tangente al camino, y su largo es la rapidez", size=34).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
