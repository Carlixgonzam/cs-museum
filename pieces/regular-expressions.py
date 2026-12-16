import math
import manimgx as m
from style import Piece, flight, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

IN, OUT, LEVEL = -6.1, -3.3, 0.35


def smooth(a, b, steps=20):
    points = []
    for k in range(steps + 1):
        t = k / steps
        s = t * t * (3 - 2 * t)
        points.append([a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * s, 0])
    return points


def side(height):
    return [*smooth((IN, LEVEL), (IN + 0.9, LEVEL + height)), *smooth((OUT - 0.9, LEVEL + height), (OUT, LEVEL))]


def back():
    points = []
    for k in range(41):
        t = k / 40
        points.append([OUT + (IN - OUT) * t, LEVEL - 1.75 * math.sin(math.pi * t) ** 0.6, 0])
    return points


STOPS = [(-2.55, "a"), (-1.65, "b"), (-0.75, "b")]


class Room(Piece):
    def construct(self):
        title = words("Una expresión leída como una vía de tren", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        pattern = tex("(", "a", r"\mid", "b", ")^*", "a", "b", "b", size=60).move_to([3.8, 2.0, 0])
        self.play(m.FadeIn(title), m.FadeIn(pattern))

        def track(points, color=MUTED):
            return m.VMobject(color=color, stroke_width=4).set_points_as_corners(points)

        def sign(letter, x, y, color=INK):
            return m.VGroup(m.Circle(radius=0.3, color=color, fill_color="#000000", fill_opacity=1, stroke_width=4).move_to([x, y, 0]), tex(letter, size=36, color=color).move_to([x, y, 0])).set_z_index(3)

        middle = (IN + OUT) / 2
        choice = m.VGroup(track(side(0.8)), track(side(-0.8)), sign("a", middle, LEVEL + 0.8, BLUE), sign("b", middle, LEVEL - 0.8, ORANGE))
        loop = flight(back(), GREEN, 4, 0.18)
        straight = m.VGroup(track([[OUT, LEVEL, 0], [-0.1, LEVEL, 0]]), *[sign(letter, x, LEVEL, AMBER) for x, letter in STOPS])
        ends = m.VGroup(m.Dot([IN, LEVEL, 0], radius=0.09, color=INK), m.Dot([OUT, LEVEL, 0], radius=0.09, color=INK), flight([[-0.45 + 0.05 * k, LEVEL, 0] for k in range(11)], MUTED, 4, 0.18))
        skip = track([[IN, LEVEL, 0], [OUT, LEVEL, 0]])
        steps = [(choice, r"a \mid b", "unión: una o la otra", BLUE, 1.1), (m.VGroup(loop, skip), r"(a \mid b)^*", "estrella: cero o más vueltas", GREEN, 0.45), (straight, "abb", "concatenación: una tras otra", AMBER, -0.2)]
        self.play(m.FadeIn(ends[0]), m.FadeIn(ends[1]), run_time=0.4)
        for drawing, formula, reason, color, y in steps:
            row = m.VGroup(tex(formula, size=36, color=color).move_to([1.7, y, 0]), words(reason, size=28, color=color).move_to([4.8, y, 0]))
            self.play(m.FadeIn(drawing), m.FadeIn(row), run_time=0.9)
            self.wait(0.6)
        self.play(m.FadeIn(ends[2]), run_time=0.3)
        train = m.Dot([IN, LEVEL, 0], radius=0.14, color=INK).set_z_index(6)
        self.play(m.FadeIn(train), run_time=0.3)

        def ride(points, pace):
            path = m.VMobject().set_points_as_corners(points)
            self.play(m.MoveAlongPath(train, path), run_time=pace, rate_func=m.linear)

        for tour, y in (("ba", -1.2), ("", -1.8)):
            train.move_to([IN, LEVEL, 0])
            written, shown = "", None

            def write(letter):
                nonlocal written, shown
                written += letter
                fresh = tex(written, size=46, color=GREEN).move_to([3.8, y, 0])
                if shown:
                    self.remove(shown)
                self.add(fresh)
                shown = fresh

            for k, letter in enumerate(tour):
                points = side(0.8 if letter == "a" else -0.8)
                half = len(points) // 2
                ride([*points[:half], [middle, points[half][1], 0]], 0.5)
                write(letter)
                ride([[middle, points[half][1], 0], *points[half:]], 0.5)
                if k < len(tour) - 1:
                    ride(back(), 0.7)
            if not tour:
                ride([[IN, LEVEL, 0], [OUT, LEVEL, 0]], 0.7)
            before = OUT
            for x, letter in STOPS:
                ride([[before, LEVEL, 0], [x, LEVEL, 0]], 0.35)
                write(letter)
                before = x
            ride([[before, LEVEL, 0], [0.1, LEVEL, 0]], 0.35)
            self.wait(0.4)
        wrong = words("$aba$ no sale: la vía termina en $abb$", size=30, color=RED).move_to([3.8, -2.5, 0])
        self.play(m.FadeIn(wrong))
        self.wait(1.2)
        end = words("Con tres operaciones se describe cualquier lenguaje regular", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
