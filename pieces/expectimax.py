import math
import random
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

PRIZES = [(8, 1 / 2, r"\tfrac{1}{2}", BLUE), (24, 1 / 3, r"\tfrac{1}{3}", GREEN), (-12, 1 / 6, r"\tfrac{1}{6}", RED)]
HUB, SIZE = (-3.5, 0.95), 1.15
ROOT, MIDDLE = (-3.5, 1.7), [(-5.1, 0.0), (-1.9, 0.0)]
LEAVES = [[(10, -5.8), (10, -4.4)], [(9, -2.6), (100, -1.2)]]


def rim(turn, reach):
    return [HUB[0] + reach * math.cos(turn), HUB[1] + reach * math.sin(turn), 0]


def wedge(start, end, color):
    edge = [rim(start + (end - start) * k / 40, SIZE) for k in range(41)]
    return m.Polygon([*HUB, 0], *edge, color=INK, fill_color=color, fill_opacity=0.55, stroke_width=2)


def triangle(x, y, up, color):
    s = 0.36 if up else -0.36
    return m.Polygon([x, y + s, 0], [x - 0.4, y - s * 0.8, 0], [x + 0.4, y - s * 0.8, 0], color=color, stroke_width=4)


def link(a, b, color=MUTED, width=3):
    return m.Line([a[0], a[1] - 0.36, 0], [b[0], b[1] + 0.38, 0], color=color, stroke_width=width)


class Room(Piece):
    def construct(self):
        title = words("Cuando el otro es el azar", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        wheel, turn = m.VGroup(), math.pi / 2
        for prize, odds, text, color in PRIZES:
            end = turn - 2 * math.pi * odds
            wheel.add(wedge(turn, end, color), tex(text, size=32).move_to(rim((turn + end) / 2, 0.68)), tex(str(prize), size=38, color=color).move_to(rim((turn + end) / 2, 1.58)))
            turn = end
        spin = m.ValueTracker(math.pi / 2)
        needle = m.always_redraw(lambda: m.Line([*HUB, 0], rim(spin.get_value(), 1.0), color=AMBER, stroke_width=7).set_z_index(5))
        ask = words("la ruleta decide cuánto se gana", size=28).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(wheel), m.FadeIn(needle), m.FadeIn(ask))
        self.play(spin.animate.set_value(math.pi / 2 - 5 * math.pi - 0.9), run_time=1.6)
        formula = tex(r"\tfrac{1}{2} \cdot 8 + \tfrac{1}{3} \cdot 24 + \tfrac{1}{6} \cdot (-12) = ", "10", size=36).move_to([3.8, 1.45, 0])
        formula[1].set_color(AMBER)
        name = words("valor esperado: el promedio con pesos", size=28, color=AMBER).move_to([3.8, 0.8, 0])
        self.play(m.FadeIn(formula), m.FadeIn(name))
        self.wait(0.6)

        draw, total, means = random.Random(4), 0, []
        for k in range(1, 601):
            total += draw.choices([p[0] for p in PRIZES], [p[1] for p in PRIZES])[0]
            means.append(total / k)
        left, low, high = -5.6, -2.75, 1.5

        def spot(k, value):
            return [left + 4.2 * k / 600, low + high * (value + 2) / 22, 0]

        floor = m.Line([left, low, 0], [left + 4.2, low, 0], color=MUTED, stroke_width=2)
        goal = m.DashedLine(spot(0, 10), spot(600, 10), color=AMBER, stroke_width=2)
        mark = tex("10", size=28, color=AMBER).move_to([left - 0.3, spot(0, 10)[1], 0])
        path = m.VMobject(color=INK, stroke_width=3).set_points_as_corners([spot(k, min(max(value, -2), 20)) for k, value in enumerate(means, 1)])
        note = words("promedio de 600 giros", size=26, color=MUTED).move_to([-3.5, -3.1, 0])
        self.play(m.FadeIn(floor), m.FadeIn(goal), m.FadeIn(mark), m.FadeIn(note), run_time=0.6)
        self.play(m.Create(path), spin.animate.set_value(spin.get_value() - 12 * math.pi), run_time=2.4)
        self.wait(0.7)
        self.play(*[m.FadeOut(part) for part in (wheel, needle, floor, goal, mark, path, note)], run_time=0.6)

        top = triangle(*ROOT, True, BLUE)
        rivals = m.VGroup(*[triangle(*place, False, RED) for place in MIDDLE])
        coins = m.VGroup(*[m.Circle(radius=0.38, color=GREEN, stroke_width=4).move_to([*place, 0]) for place in MIDDLE])
        lines = m.VGroup(*[link(ROOT, place) for place in MIDDLE])
        for place, row in zip(MIDDLE, LEAVES):
            for value, x in row:
                lines.add(link(place, (x, -1.65)))
        ends = m.VGroup(*[tex(str(value), size=42).move_to([x, -1.65, 0]) for row in LEAVES for value, x in row])
        self.play(m.FadeIn(top), m.FadeIn(rivals), m.FadeIn(lines), m.FadeIn(ends))

        def solve(results, best, color, text, y):
            marks = m.VGroup(*[tex(value, size=38, color=color).move_to([x + side, 0.12, 0]) for value, (x, _), side in zip(results, MIDDLE, (-0.95, 0.95))])
            self.play(m.FadeIn(words(text, size=28, color=color).move_to([3.8, y, 0])), m.FadeIn(marks), run_time=0.8)
            self.wait(0.4)
            road = link(ROOT, MIDDLE[best], BLUE, 8)
            worth = tex(results[best], size=42, color=BLUE).move_to([ROOT[0] + 0.95, ROOT[1], 0])
            self.play(m.FadeIn(road), m.FadeIn(worth), run_time=0.6)
            self.wait(0.9)
            return m.VGroup(marks, road, worth)

        first = solve(["10", "9"], 0, RED, "si es un rival, manda el menor: 10", -0.1)
        halves = m.VGroup(*[tex(r"\tfrac{1}{2}", size=28, color=GREEN).move_to([(place[0] + x) / 2 + (-0.28 if k == 0 else 0.28), -0.8, 0]) for place, row in zip(MIDDLE, LEAVES) for k, (_, x) in enumerate(row)])
        self.play(m.FadeOut(first), m.FadeOut(rivals), m.FadeIn(coins), m.FadeIn(halves), run_time=0.7)
        solve(["10", "54.5"], 1, GREEN, "si es una moneda, el promedio: 54.5", -0.6)
        wrong = m.VGroup(words("¿y si se confunde de oponente?", size=28, color=MUTED).move_to([3.8, -1.4, 0]), words("creyó que era moneda y era rival: pierde 1", size=28).move_to([3.8, -1.9, 0]), words("creyó que era rival y era moneda:", size=28).move_to([3.8, -2.4, 0]), words("deja de ganar 44.5 en promedio", size=28).move_to([3.8, -2.85, 0]))
        self.play(m.LaggedStart(*[m.FadeIn(row) for row in wrong], lag_ratio=0.5), run_time=2)
        self.wait(1.5)
        end = words("Contra el azar se juega por el promedio", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
