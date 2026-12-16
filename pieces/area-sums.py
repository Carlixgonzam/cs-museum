import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

LEFT, LOW, SIDE = -6.0, -2.7, 4.9


def at(x, y):
    return [LEFT + SIDE * x, LOW + SIDE * y, 0]


def f(x):
    return 1 - x * x


def bars(count, shift, color, opacity):
    group = m.VGroup()
    for k in range(count):
        height = f((k + shift) / count)
        if height > 0:
            group.add(m.Polygon(at(k / count, 0), at((k + 1) / count, 0), at((k + 1) / count, height), at(k / count, height), color=color, fill_color=color,
                                fill_opacity=opacity, stroke_width=max(0.6, 12 / count)))
    return group


def total(count, shift):
    return sum(f((k + shift) / count) for k in range(count)) / count


class Room(Piece):
    def construct(self):
        title = words("Encerrar un área entre escalones", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(at(0, 0), at(1.08, 0), color=MUTED, stroke_width=2), m.Line(at(0, 0), at(0, 1.06), color=MUTED, stroke_width=2),
                        tex("1", size=30, color=MUTED).move_to(at(1, -0.06)), tex("1", size=30, color=MUTED).move_to(at(-0.05, 1)))
        curve = m.VMobject(color=INK, stroke_width=6).set_points_as_corners([at(k / 100, f(k / 100)) for k in range(101)]).set_z_index(5)
        rule = tex("y = 1 - x^2", size=48).move_to([3.8, 1.9, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(rule))
        self.play(m.Create(curve), run_time=1.2)
        short = words("por dentro se quedan cortos", size=30, color=GREEN).move_to([3.8, 1.0, 0])
        over = words("por fuera se pasan", size=30, color=RED).move_to([3.8, 0.5, 0])
        outer, inner = bars(4, 0, RED, 0.3), bars(4, 1, GREEN, 0.6).set_z_index(2)
        self.play(m.LaggedStart(*[m.FadeIn(part) for part in inner], lag_ratio=0.25), m.FadeIn(short))
        self.play(m.LaggedStart(*[m.FadeIn(part) for part in outer], lag_ratio=0.25), m.FadeIn(over))
        self.wait(0.4)

        def report(count):
            return m.VGroup(words(f"{count} rectángulos", size=30, color=MUTED).move_to([3.8, -0.35, 0]), tex(f"{total(count, 1):.4f}", size=46, color=GREEN).move_to([2.35, -1.0, 0]),
                            tex(r"< A <", size=44).move_to([3.8, -1.0, 0]), tex(f"{total(count, 0):.4f}", size=46, color=RED).move_to([5.25, -1.0, 0]))

        shown = report(4)
        self.play(m.FadeIn(shown))
        self.wait(0.8)
        for count in (8, 16, 32, 64):
            more, less, fresh = bars(count, 0, RED, 0.3), bars(count, 1, GREEN, 0.6).set_z_index(2), report(count)
            self.play(m.FadeOut(outer), m.FadeOut(inner), m.FadeIn(more), m.FadeIn(less), m.FadeOut(shown, run_time=0.3), m.FadeIn(fresh), run_time=0.9)
            outer, inner, shown = more, less, fresh
            self.wait(0.7)
        answer = tex(r"A = \lim_{n \to \infty} \sum_{k=1}^{n} f(x_k)\, \Delta x = \frac{2}{3}", size=42, color=GREEN).move_to([3.8, -2.3, 0])
        self.play(m.FadeIn(answer))
        self.wait(1)
        end = words("El área es el único número que cabe entre las dos sumas", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
