import manimgx as m
import numpy as np

from style import AMBER, DIM, INK, MUTED, RAINBOW, Piece, tex, words

N = 7
LAST = 20
CENTER = np.array([-3.3, -0.1, 0.0])


def direction(r):
    angle = np.pi / 2 - 2 * np.pi * r / N
    return np.array([np.cos(angle), np.sin(angle), 0.0])


def side(r):
    d = direction(r)
    return np.array([d[1], -d[0], 0.0])


def spiral_point(k):
    return CENTER + (1.2 + 0.68 * (k // N)) * direction(k % N)


class Clock(Piece):
    def construct(self):
        spacing = 12.4 / LAST
        dots, labels = [], []
        for k in range(LAST + 1):
            point = np.array([-6.2 + k * spacing, -2.4, 0.0])
            dots.append(m.Dot(point, radius=0.08, color=INK))
            labels.append(tex(str(k), size=26, color=MUTED).next_to(point, m.DOWN, buff=0.2))
        axis = m.Line([-6.6, -2.4, 0], [6.6, -2.4, 0], stroke_color=DIM, stroke_width=2)

        self.play(m.Create(axis), run_time=0.8)
        self.play(m.LaggedStart(*(m.FadeIn(m.VGroup(d, t), shift=0.1 * m.UP) for d, t in zip(dots, labels)),
                                lag_ratio=0.06), run_time=2.0)
        self.wait(0.8)

        title = tex(r"\text{módulo } 7", size=46).to_corner(m.UR, buff=0.7)
        self.play(m.Write(title), run_time=0.8)

        moves = []
        for k, (dot, label) in enumerate(zip(dots, labels)):
            target = spiral_point(k)
            color = RAINBOW[k % N]
            moves.append(m.AnimationGroup(
                dot.animate.move_to(target).set_color(color),
                label.animate.move_to(target + 0.38 * side(k % N)).set_color(color),
            ))
        self.play(m.FadeOut(axis), m.LaggedStart(*moves, lag_ratio=0.12), run_time=5.5)
        self.wait(0.6)

        rays = m.VGroup(*(m.Line(CENTER + 0.45 * direction(r), CENTER + 3.1 * direction(r), stroke_color=DIM,
                                 stroke_width=2) for r in range(N)))
        self.play(m.LaggedStart(*(m.Create(ray) for ray in rays), lag_ratio=0.1), run_time=1.4)
        self.wait(0.6)

        same = [3, 10, 17]
        self.play(*(dots[k].animate.scale(1.5).set_color(AMBER) for k in same),
                  *(labels[k].animate.set_color(AMBER) for k in same),
                  rays[3].animate.set_stroke(AMBER, width=3),
                  *(labels[k].animate.set_opacity(0.35) for k in range(LAST + 1) if k not in same),
                  *(dots[k].animate.set_opacity(0.35) for k in range(LAST + 1) if k not in same),
                  run_time=1.2)

        claim = tex(r"3 \equiv 10 \equiv 17 \pmod{7}", size=44)
        reason = tex(r"17 - 3 = 14 = 2 \cdot 7", size=40, color=MUTED)
        same_ray = words("caen en el mismo rayo", size=32, color=MUTED)
        column = m.VGroup(claim, same_ray, reason).arrange(m.DOWN, aligned_edge=m.LEFT, buff=0.4)
        column.move_to([3.4, 0.8, 0]).align_to([0.9, 0, 0], m.LEFT)
        self.play(m.Write(claim), run_time=1.4)
        self.play(m.FadeIn(same_ray, shift=0.1 * m.UP))
        self.wait(1.0)
        self.play(m.Write(reason), run_time=1.2)
        self.wait(1.6)

        rule = tex(r"a \equiv b \pmod{n}", r"\iff", r"n \mid a - b", size=40)
        rule.next_to(column, m.DOWN, buff=0.9).align_to(column, m.LEFT)
        rule[0].set_color(AMBER)
        self.play(m.Write(rule), run_time=1.6)
        self.wait(3)
