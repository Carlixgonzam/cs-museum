import math
import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, AMBER, RED, GREEN


def clock(n, center, radius):
    spots = {}
    group = m.VGroup()
    for k in range(n):
        angle = math.pi / 2 - 2 * math.pi * k / n
        spot = [center[0] + radius * math.cos(angle), center[1] + radius * math.sin(angle), 0]
        spots[k] = spot
        group.add(m.Dot(spot, radius=0.07, color=DIM), tex(str(k), size=30, color=MUTED).move_to(
            [center[0] + (radius + 0.4) * math.cos(angle), center[1] + (radius + 0.4) * math.sin(angle), 0]
        ))
    circle = m.Circle(radius=radius, color=DIM, stroke_width=2).move_to(center)
    return spots, m.VGroup(circle, group)


def jump(spots, a, b, color):
    return m.CurvedArrow(spots[a], spots[b], angle=-0.9, color=color, stroke_width=3, tip_length=0.18)


class Room(Piece):
    def construct(self):
        title = words("Multiplicar por 3, módulo 7", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        left = [-3.3, -0.4, 0]
        spots, face = clock(7, left, 1.9)
        self.play(m.FadeIn(title))
        self.play(m.Create(face))
        table = m.VGroup()
        arrows = m.VGroup()
        for k in range(1, 7):
            target = 3 * k % 7
            color = AMBER if target == 1 else BLUE
            arrows.add(jump(spots, k, target, color))
            table.add(tex(rf"3 \cdot {k} \equiv {target}", size=36, color=AMBER if target == 1 else INK))
        table.arrange(m.DOWN, aligned_edge=m.LEFT, buff=0.22).move_to([2.6, -0.3, 0])
        for arrow, row in zip(arrows, table):
            self.play(m.Create(arrow), m.FadeIn(row), run_time=0.7)
        self.wait(0.8)
        found = words("$3 \\cdot 5 \\equiv 1$: el inverso de 3 es 5", size=34, color=AMBER).to_edge(m.DOWN, buff=0.5)
        self.play(m.FadeIn(found), m.Indicate(table[4], color=AMBER))
        self.wait(2)

        self.play(m.FadeOut(arrows), m.FadeOut(table), m.FadeOut(face), m.FadeOut(found))
        second = words("Multiplicar por 2, módulo 8", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, second))
        spots8, face8 = clock(8, left, 1.9)
        self.play(m.Create(face8))
        arrows8 = m.VGroup(*[jump(spots8, k, 2 * k % 8, RED) for k in range(1, 8)])
        self.play(m.LaggedStart(*[m.Create(a) for a in arrows8], lag_ratio=0.25), run_time=2.5)
        odds = m.VGroup(*[m.Circle(radius=0.22, color=RED).move_to(spots8[k]) for k in (1, 3, 5, 7)])
        self.play(m.Create(odds))
        never = tex(r"2 \cdot x \not\equiv 1 \pmod 8", size=40, color=RED).move_to([2.8, 0.4, 0])
        reason = tex(r"\operatorname{mcd}(2, 8) = 2", size=40).move_to([2.8, -0.6, 0])
        self.play(m.Write(never))
        self.play(m.Write(reason))
        self.wait(1.2)
        rule = words("$a$ tiene inverso módulo $n$ si y solo si $\\operatorname{mcd}(a, n) = 1$", size=34, color=AMBER).to_edge(m.DOWN, buff=0.5)
        self.play(m.FadeIn(rule))
        self.wait(3)
