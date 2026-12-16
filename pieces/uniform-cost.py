import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

SPOTS = {"Usaquén": (-6.2, 1.5), "Parque 93": (-4.3, 1.5), "Chapinero": (-2.4, 1.5), "Teusaquillo": (-0.8, 0.6), "Centro Internacional": (-2.4, -0.1),
         "Terminal": (-4.2, -0.1), "Salitre": (-6.2, -0.1), "El Dorado": (-6.4, -1.95), "Fontibón": (-4.7, -2.2), "Kennedy": (-2.7, -1.9)}
NAMES = {"Teusaquillo": (0.45, 0.6), "Centro Internacional": (0.75, -0.55), "El Dorado": (0, -0.58), "Fontibón": (0, -0.58), "Kennedy": (0, -0.58)}
ROADS = {("Usaquén", "Parque 93"): 3, ("Parque 93", "Chapinero"): 4, ("Chapinero", "Teusaquillo"): 4, ("Chapinero", "Centro Internacional"): 5, ("Teusaquillo", "Centro Internacional"): 4,
         ("Centro Internacional", "Terminal"): 6, ("Terminal", "Salitre"): 3, ("Salitre", "El Dorado"): 4, ("El Dorado", "Fontibón"): 3, ("Salitre", "Fontibón"): 3, ("Fontibón", "Kennedy"): 5, ("Terminal", "Kennedy"): 5}
START, GOAL = "Usaquén", "Fontibón"


class Room(Piece):
    def construct(self):
        title = words("De Usaquén a Fontibón", size=36, color=MUTED).to_edge(m.UP, buff=0.5)

        def road(a, b, color=MUTED, width=3):
            return m.Line([*SPOTS[a], 0], [*SPOTS[b], 0], color=color, stroke_width=width)

        def toll(a, b, cost):
            (x, y), (u, v) = SPOTS[a], SPOTS[b]
            length = math.dist((x, y), (u, v))
            return tex(str(cost), size=30, color=MUTED).move_to([(x + u) / 2 - 0.24 * (v - y) / length, (y + v) / 2 + 0.24 * (u - x) / length, 0])

        def ball(name, color, fill):
            return m.Circle(radius=0.31, color=color, fill_color=fill, fill_opacity=1, stroke_width=4).move_to([*SPOTS[name], 0]).set_z_index(3)

        signs = m.VGroup()
        for name, (x, y) in SPOTS.items():
            dx, dy = NAMES.get(name, (0, 0.56))
            signs.add(words(name, size=24, color=GREEN if name == GOAL else INK).move_to([x + dx, y + dy, 0]))
        self.play(m.FadeIn(title), *[m.FadeIn(road(a, b)) for a, b in ROADS], *[m.FadeIn(toll(a, b, cost)) for (a, b), cost in ROADS.items()], *[m.FadeIn(ball(name, GREEN if name == GOAL else MUTED, "#000000")) for name in SPOTS], m.FadeIn(signs))
        rule = words("siempre se abre el más barato del margen", size=28).move_to([3.8, 2.1, 0])
        head = words("margen", size=28, color=MUTED).move_to([3.8, 1.5, 0])
        self.play(m.FadeIn(rule), m.FadeIn(head))
        self.wait(0.4)
        cost, parent, margin, opened = {START: 0}, {}, {START}, []
        listed, digits = m.VGroup(), {}

        def queue():
            nonlocal listed
            self.remove(listed)
            listed = m.VGroup()
            for k, name in enumerate(sorted(margin, key=cost.get)):
                listed.add(m.VGroup(words(name, size=30, color=AMBER if k == 0 else INK).move_to([3.3, 1.0 - 0.45 * k, 0]), tex(str(cost[name]), size=34, color=AMBER if k == 0 else INK).move_to([5.8, 1.0 - 0.45 * k, 0])))
            self.add(listed)

        def number(name):
            if name in digits:
                self.remove(digits[name])
            digits[name] = tex(str(cost[name]), size=30).move_to([*SPOTS[name], 0]).set_z_index(5)
            self.add(digits[name])

        number(START)
        queue()
        self.wait(0.4)
        while margin:
            name = min(margin, key=cost.get)
            margin.discard(name)
            opened.append(name)
            color = GREEN if name == GOAL else BLUE
            trail = [m.Create(road(parent[name], name, color, 8))] if name in parent else []
            self.play(m.FadeIn(ball(name, color, color).set_z_index(4)), *trail, run_time=0.6)
            if name == GOAL:
                queue()
                break
            late = None
            for (a, b), toll_cost in ROADS.items():
                near = b if a == name else a if b == name else None
                if near is None or near in opened:
                    continue
                total = cost[name] + toll_cost
                if total < cost.get(near, 999):
                    cost[near], parent[near] = total, name
                    margin.add(near)
                    number(near)
                else:
                    late = (near, total)
            queue()
            if late and late[0] == GOAL:
                other = words(f"por Kennedy daría {late[1]}: no mejora el {cost[GOAL]}", size=28, color=RED).move_to([3.8, -0.75, 0])
                self.play(m.FadeIn(other))
                self.wait(0.6)
            self.wait(0.4)
        route, name = [], GOAL
        while name in parent:
            route.append((parent[name], name))
            name = parent[name]
        self.play(m.LaggedStart(*[m.Create(road(a, b, AMBER, 9).set_z_index(1)) for a, b in route[::-1]], lag_ratio=0.5), run_time=1.5)
        done = words(f"le toca el turno a Fontibón, con costo {cost[GOAL]}", size=28, color=GREEN).move_to([3.8, -1.35, 0])
        self.play(m.FadeIn(done))
        why = m.VGroup(words("lo que queda en el margen ya cuesta más,", size=28).move_to([3.8, -2.05, 0]), words("así que nada puede mejorarlo", size=28).move_to([3.8, -2.5, 0]))
        self.play(m.FadeIn(why))
        self.wait(1.4)
        end = words("Cuando un lugar sale del margen, su camino ya es el mejor", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
