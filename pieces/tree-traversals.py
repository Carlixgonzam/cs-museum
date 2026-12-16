import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, INK

SPOTS = {50: (-3.5, 1.9), 30: (-5.1, 0.45), 70: (-1.9, 0.45), 20: (-5.95, -1.0), 40: (-4.25, -1.0), 60: (-2.75, -1.0), 80: (-1.05, -1.0)}
KIDS = {50: (30, 70), 30: (20, 40), 70: (60, 80)}
OUT = 0.55


class Room(Piece):
    def construct(self):
        title = words("Darle la vuelta al árbol una sola vez", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        lines = [m.Line([*SPOTS[a], 0], [*SPOTS[b], 0], color=MUTED, stroke_width=3) for a, row in KIDS.items() for b in row]
        balls = {key: m.VGroup(m.Circle(radius=0.36, color=INK, fill_color="#000000", fill_opacity=1, stroke_width=3.5), tex(str(key), size=34)).move_to([*spot, 0]).set_z_index(3) for key, spot in SPOTS.items()}
        self.play(m.FadeIn(title), *[m.FadeIn(part) for part in (*lines, *balls.values())])
        plans = {"left": ("preorden: al pasar por la izquierda", BLUE, 2.1), "under": ("inorden: al pasar por debajo", GREEN, 0.75), "right": ("posorden: al pasar por la derecha", ORANGE, -0.6)}
        self.play(*[m.FadeIn(words(text, size=28, color=color).move_to([3.8, y, 0])) for text, color, y in plans.values()])
        self.wait(0.5)

        def near(key, angle):
            x, y = SPOTS[key]
            return [x + OUT * math.cos(math.radians(angle)), y + OUT * math.sin(math.radians(angle)), 0]

        stops = []

        def walk(key):
            left, right = KIDS.get(key, (None, None))
            stops.append((near(key, 135), None, key))
            stops.append((near(key, 180), "left", key))
            stops.append((near(key, 215), None, key))
            if left:
                walk(left)
            stops.append((near(key, 270), "under", key))
            if right:
                walk(right)
            stops.append((near(key, -35), None, key))
            stops.append((near(key, 0), "right", key))
            stops.append((near(key, 45), None, key))

        walk(50)
        orders = {"left": [], "under": [], "right": []}
        walker = m.Dot(stops[0][0], radius=0.11, color=AMBER).set_z_index(6)
        self.play(m.FadeIn(walker), run_time=0.3)
        for number, ((a, _, _), (b, kind, key)) in enumerate(zip(stops, stops[1:])):
            trail = m.Line(a, b, color=AMBER, stroke_width=3)
            moves = [walker.animate.move_to(b), m.Create(trail)]
            pace = max(0.1, 0.12 * math.dist(a, b) / 0.45) if number > 14 else 0.22
            self.play(*moves, run_time=pace, rate_func=m.linear)
            if kind:
                k = len(orders[kind])
                _, color, y = plans[kind]
                orders[kind].append(key)
                dot = m.Dot(b, radius=0.07, color=color).set_z_index(5)
                self.play(m.FadeIn(dot), m.FadeIn(tex(str(key), size=38, color=color).move_to([1.55 + 0.75 * k, y - 0.55, 0])), run_time=0.22)
        assert orders["left"] == [50, 30, 20, 40, 70, 60, 80] and orders["under"] == sorted(SPOTS) and orders["right"] == [20, 40, 30, 60, 80, 70, 50]
        self.wait(0.4)
        notes = m.VGroup(
            words("en un árbol de búsqueda,", size=28, color=GREEN).move_to([3.8, -2.0, 0]),
            words("el inorden sale ordenado", size=28, color=GREEN).move_to([3.8, -2.45, 0]),
        )
        cost = words("se pasa 3 veces por cada nodo: $O(n)$", size=28, color=AMBER).move_to([-3.5, -2.3, 0])
        self.play(m.FadeIn(notes))
        self.wait(0.5)
        self.play(m.FadeIn(cost))
        self.wait(1.5)
        end = words("Es el mismo paseo: solo cambia cuándo se anota", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
