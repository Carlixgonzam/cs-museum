import math
import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, AMBER, RED, GREEN

P = 7


def spot(k, center, radius):
    angle = math.pi / 2 - 2 * math.pi * (k - 1) / (P - 1)
    return [center[0] + radius * math.cos(angle), center[1] + radius * math.sin(angle), 0]


def face(center):
    circle = m.Circle(radius=1.7, color=DIM, stroke_width=2).move_to(center)
    labels = m.VGroup(*[tex(str(k), size=32, color=MUTED).move_to(spot(k, center, 2.1)) for k in range(1, P)])
    dots = m.VGroup(*[m.Dot(spot(k, center, 1.7), radius=0.06, color=DIM) for k in range(1, P)])
    return m.VGroup(circle, dots, labels)


def walk(scene, base, center, color):
    value = 1
    seen = [1]
    arrows = m.VGroup()
    for _ in range(P - 1):
        new = value * base % P
        if new == value:
            break
        arrow = m.Arrow(spot(value, center, 1.7), spot(new, center, 1.7), buff=0.1, color=color, stroke_width=3, max_tip_length_to_length_ratio=0.12)
        arrows.add(arrow)
        scene.play(m.GrowArrow(arrow), run_time=0.55)
        value = new
        if value == 1:
            break
        seen.append(value)
    return arrows, seen


class Room(Piece):
    def construct(self):
        title = words("Potencias módulo 7: ¿quién las recorre todas?", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        left = [-3.4, -0.5, 0]
        right = [3.4, -0.5, 0]
        self.play(m.FadeIn(title))
        self.play(m.Create(face(left)), m.Create(face(right)))
        two = tex(r"2^k", size=44, color=BLUE).move_to([-5.9, 1.4, 0])
        three = tex(r"3^k", size=44, color=AMBER).move_to([0.9, 1.4, 0])
        self.play(m.Write(two))
        _, seen_two = walk(self, 2, left, BLUE)
        short = words("ciclo de largo 3", size=30, color=BLUE).move_to([-3.4, -3.1, 0])
        self.play(m.FadeIn(short))
        self.wait(1.5)
        self.play(m.Write(three))
        _, seen_three = walk(self, 3, right, AMBER)
        full = words("pasa por los 6: raíz primitiva", size=30, color=AMBER).move_to([3.4, -3.1, 0])
        self.play(m.FadeIn(full))
        self.wait(1.2)
        end = words("Módulo un primo $p$ siempre existe una raíz primitiva", size=34).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, end))
        self.wait(3)
