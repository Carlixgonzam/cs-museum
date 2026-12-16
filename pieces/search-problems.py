import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

CENTER, REACH = (-3.5, -0.35), (2.35, 2.05)
START, GOAL = (1, 3, 2), (1, 2, 3)
SHADES = {1: AMBER, 2: ORANGE, 3: BLUE}


def flip(stack, count):
    return stack[:count][::-1] + stack[count:]


def walk(first):
    path, count = [START], first
    while path[-1] != GOAL:
        path.append(flip(path[-1], count))
        count = 5 - count
    return path


LEFT, RIGHT = walk(2), walk(3)
RING = LEFT + RIGHT[1:-1][::-1]


def spot(stack):
    turn = math.pi - math.pi * RING.index(stack) / 3
    return [CENTER[0] + REACH[0] * math.cos(turn), CENTER[1] + REACH[1] * math.sin(turn), 0]


class Room(Piece):
    def construct(self):
        title = words("Ordenar una torre de pancakes", size=36, color=MUTED).to_edge(m.UP, buff=0.5)

        def tower(stack):
            x, y, _ = spot(stack)
            return m.VGroup(*[m.RoundedRectangle(width=0.35 + 0.32 * size, height=0.21, corner_radius=0.1, color=SHADES[size], fill_color=SHADES[size], fill_opacity=0.75, stroke_width=2).move_to([x, y + 0.25 - 0.25 * k, 0]) for k, size in enumerate(stack)]).set_z_index(3)

        def road(a, b, color=MUTED, width=3):
            p, q = spot(a), spot(b)
            length = math.dist(p, q)
            ux, uy = (q[0] - p[0]) / length, (q[1] - p[1]) / length
            gap = 0.82 if abs(uy) < 0.1 else 0.6
            return m.Line([p[0] + gap * ux, p[1] + gap * uy, 0], [q[0] - gap * ux, q[1] - gap * uy, 0], color=color, stroke_width=width)

        def price(a, b):
            p, q = spot(a), spot(b)
            x, y = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
            away = math.dist((x, y), CENTER)
            count = next(k for k in (2, 3) if flip(a, k) == b)
            return count, tex(str(count), size=34, color=MUTED).move_to([x + 0.35 * (x - CENTER[0]) / away, y + 0.35 * (y - CENTER[1]) / away, 0])

        towers = {stack: tower(stack) for stack in RING}
        first = words("estado inicial", size=28, color=AMBER).move_to([3.8, 2.1, 0])
        mark = m.RoundedRectangle(width=1.65, height=1.1, corner_radius=0.15, color=AMBER, stroke_width=5).move_to(spot(START))
        self.play(m.FadeIn(title), m.FadeIn(towers[START]), m.FadeIn(mark), m.FadeIn(first))
        self.wait(0.6)
        action = words("acción: meter la espátula y voltear lo de arriba", size=28).move_to([3.8, 1.5, 0])
        cost = words("costo: cuántos pancakes se voltean", size=28, color=MUTED).move_to([3.8, 1.0, 0])
        self.play(m.FadeIn(action))
        seen, layer = {START}, [START]
        told = False
        while layer:
            fresh, parts = [], []
            for stack in layer:
                for count in (2, 3):
                    near = flip(stack, count)
                    if near not in seen:
                        seen.add(near)
                        fresh.append(near)
                        parts += [m.FadeIn(road(stack, near)), m.FadeIn(price(stack, near)[1]), m.TransformFromCopy(towers[stack], towers[near])]
                    elif near in fresh:
                        parts += [m.FadeIn(road(stack, near)), m.FadeIn(price(stack, near)[1])]
            if parts:
                self.play(*parts, *([] if told else [m.FadeIn(cost)]), run_time=1.1)
                told = True
                self.wait(0.35)
            layer = fresh
        states = words("con 3 pancakes hay $3! = 6$ estados", size=28, color=BLUE).move_to([3.8, 0.4, 0])
        self.play(m.FadeIn(states))
        x, y, _ = spot(GOAL)
        ring = m.RoundedRectangle(width=1.65, height=1.1, corner_radius=0.15, color=GREEN, stroke_width=5).move_to([x, y, 0])
        goal = words("meta: de menor a mayor", size=28, color=GREEN).move_to([3.8, -0.2, 0])
        self.play(m.FadeIn(ring), m.FadeIn(goal))
        self.wait(0.7)
        totals = []
        for path, y, color in ((RIGHT, -1.05, RED), (LEFT, -1.65, AMBER)):
            counts = [price(a, b)[0] for a, b in zip(path, path[1:])]
            totals.append(sum(counts))
            self.play(m.LaggedStart(*[m.Create(road(a, b, color, 8)) for a, b in zip(path, path[1:])], lag_ratio=0.8), run_time=1.4)
            side = "por abajo" if path is RIGHT else "por arriba"
            self.play(m.FadeIn(words(f"{side}: ${' + '.join(map(str, counts))} = {sum(counts)}$", size=32, color=color).move_to([3.8, y, 0])), run_time=0.6)
            self.wait(0.4)
        tell = words("tres pasos los dos, pero uno cuesta menos", size=28).move_to([3.8, -2.4, 0])
        self.play(m.FadeIn(tell))
        self.wait(1.3)
        end = words("Resolver el problema es encontrar un camino en un grafo", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
