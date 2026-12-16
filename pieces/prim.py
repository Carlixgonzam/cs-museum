import math
import manimgx as m
from style import Net, Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

SPOTS = {"A": (-6.3, 1.7), "B": (-4.1, 1.9), "C": (-1.7, 1.5), "D": (-5.6, -0.2), "E": (-2.9, -0.1), "F": (-4.3, -1.9), "G": (-1.3, -1.7)}
COSTS = {("A", "B"): 7, ("A", "D"): 5, ("B", "C"): 8, ("B", "D"): 9, ("B", "E"): 4, ("C", "E"): 3, ("D", "E"): 15, ("D", "F"): 6, ("E", "F"): 10, ("E", "G"): 12, ("F", "G"): 11}


def cheapest():
    group = {name: name for name in SPOTS}
    total = 0
    for (a, b), cost in sorted(COSTS.items(), key=lambda item: item[1]):
        if group[a] != group[b]:
            old, new = group[a], group[b]
            group = {name: new if tag == old else tag for name, tag in group.items()}
            total += cost
    return total


class Room(Piece):
    def construct(self):
        title = words("Conectar todo gastando lo menos posible", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        net = Net(SPOTS, COSTS, directed=False)
        tolls = []
        for (a, b), cost in COSTS.items():
            (x, y), (u, v) = SPOTS[a], SPOTS[b]
            length = math.dist((x, y), (u, v))
            tolls.append(tex(str(cost), size=30, color=MUTED).move_to([(x + u) / 2 - 0.25 * (v - y) / length, (y + v) / 2 + 0.25 * (u - x) / length, 0]))
        self.play(m.FadeIn(title), *[m.FadeIn(part) for part in (*net.parts(), *tolls)])
        head = words("arcos en la cola", size=26, color=MUTED).move_to([2.4, 2.1, 0])
        rail = m.Line([1.2, 1.85, 0], [3.6, 1.85, 0], color=DIM, stroke_width=2)
        rule = m.VGroup(words("sale siempre", size=28, color=AMBER).move_to([5.3, 1.7, 0]), words("el más barato", size=28, color=AMBER).move_to([5.3, 1.25, 0]))
        self.play(m.FadeIn(head), m.FadeIn(rail), m.FadeIn(rule))
        tree, queue, shown, total = set(), [], {}, 0
        meter = tex("0", size=56, color=GREEN).move_to([5.3, -0.75, 0])
        self.play(m.FadeIn(words("costo", size=28, color=GREEN).move_to([5.3, -0.15, 0])), m.FadeIn(meter), run_time=0.4)

        def line(pair):
            a, b = pair
            return m.VGroup(tex(str(COSTS[pair]), size=34).move_to([1.8, 0, 0]), tex(rf"\mathrm{{{a}}}\,\mathrm{{{b}}}", size=34).move_to([3.0, 0, 0]))

        def settle(pace):
            queue.sort(key=COSTS.get)
            moves = []
            for k, pair in enumerate(queue):
                y = 1.5 - 0.45 * k
                if pair in shown:
                    moves.append(shown[pair].animate.move_to([2.4, y, 0]))
                else:
                    shown[pair] = line(pair).move_to([2.4, y, 0])
                    moves.append(m.FadeIn(shown[pair]))
            if moves:
                self.play(*moves, run_time=pace)

        def join(name, moves=()):
            tree.add(name)
            self.play(net.balls[name].animate.set_stroke(GREEN, width=6), *moves, run_time=0.45)
            fresh = [pair for pair in COSTS if name in pair and not (set(pair) <= tree)]
            queue.extend(fresh)
            if fresh:
                self.play(*[net.arcs[pair].animate.set_stroke(AMBER, width=5) for pair in fresh], run_time=0.25)
            settle(0.4)

        join("A")
        self.wait(0.4)
        warned = False
        while len(tree) < len(SPOTS):
            pair = queue.pop(0)
            row = shown.pop(pair)
            if set(pair) <= tree:
                strike = m.Line([1.5, 1.5, 0], [3.3, 1.5, 0], color=RED, stroke_width=4).set_z_index(5)
                moves = [m.FadeIn(strike), net.arcs[pair].animate.set_stroke(DIM, width=3)]
                if not warned:
                    warned = True
                    moves.append(m.FadeIn(m.VGroup(words("si ya une a dos del árbol, se bota:", size=28, color=RED).move_to([3.8, -2.15, 0]), words("no conecta a nadie nuevo", size=28, color=RED).move_to([3.8, -2.6, 0]))))
                self.play(*moves, run_time=0.5)
                self.wait(0.2)
                self.play(m.FadeOut(strike), m.FadeOut(row), run_time=0.25)
                settle(0.3)
                continue
            name = pair[0] if pair[1] in tree else pair[1]
            total += COSTS[pair]
            fresh = tex(str(total), size=56, color=GREEN).move_to(meter.get_center())
            self.play(row.animate.set_color(GREEN), run_time=0.25)
            join(name, (net.arcs[pair].animate.set_stroke(GREEN, width=9), m.FadeOut(row), m.FadeOut(meter), m.FadeIn(fresh)))
            meter = fresh
            self.wait(0.15)
        assert total == cheapest()
        used = words(f"7 vértices con 6 arcos: {total}", size=28, color=GREEN).move_to([-3.8, -2.75, 0])
        self.play(*[net.arcs[pair].animate.set_stroke(DIM, width=3) for pair in queue], m.FadeIn(used))
        self.wait(1.6)
        end = words("El arco más barato que sale del árbol siempre sirve", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
