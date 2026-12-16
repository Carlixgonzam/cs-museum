import math
import manimgx as m
from style import Net, Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

SPOTS = {"A": (-6.2, 1.3), "B": (-4.0, 1.9), "C": (-1.4, 1.3), "D": (-5.7, -1.2), "E": (-3.5, -0.2), "F": (-1.2, -1.3)}
COSTS = {("A", "B"): 4, ("A", "D"): 7, ("B", "C"): 9, ("B", "E"): 3, ("D", "E"): 5, ("C", "E"): 6, ("C", "F"): 2, ("E", "F"): 8, ("D", "F"): 10}
FIRST = [("A", "B"), ("A", "D"), ("B", "C"), ("D", "E"), ("C", "F")]


def side(arcs, start):
    seen, grow = {start}, True
    while grow:
        grow = False
        for a, b in arcs:
            if (a in seen) != (b in seen):
                seen |= {a, b}
                grow = True
    return seen


def cheapest():
    chosen = []
    for a, b in sorted(COSTS, key=COSTS.get):
        if b not in side(chosen, a):
            chosen.append((a, b))
    return sum(COSTS[arc] for arc in chosen)


class Room(Piece):
    def construct(self):
        title = words("Llevar la luz a seis pueblos", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        net = Net(SPOTS, COSTS, directed=False)
        tolls = []
        for (a, b), cost in COSTS.items():
            (x, y), (u, v) = SPOTS[a], SPOTS[b]
            length = math.dist((x, y), (u, v))
            tolls.append(tex(str(cost), size=32, color=MUTED).move_to([(x + u) / 2 - 0.26 * (v - y) / length, (y + v) / 2 + 0.26 * (u - x) / length, 0]))
        self.play(m.FadeIn(title), *[m.FadeIn(part) for part in (*net.parts(), *tolls)])
        tree = list(FIRST)
        self.play(*[net.arcs[arc].animate.set_stroke(GREEN, width=8) for arc in tree])
        total = sum(COSTS[arc] for arc in tree)
        facts = m.VGroup(words("conecta a todos con 5 cables, sin vueltas:", size=28).move_to([3.8, 2.1, 0]), words("es un árbol de recubrimiento", size=28, color=GREEN).move_to([3.8, 1.65, 0]))
        meter = words(f"costo {total}", size=36, color=GREEN).move_to([-3.6, -2.4, 0])
        self.play(m.FadeIn(facts), m.FadeIn(meter))
        self.wait(0.9)
        notes = [
            m.VGroup(words("al quitar un cable quedan dos grupos", size=28, color=AMBER).move_to([3.8, 0.8, 0])),
            m.VGroup(words("de los que cruzan de un grupo al otro,", size=28, color=AMBER).move_to([3.8, 0.2, 0]), words("se pone el más barato", size=28, color=AMBER).move_to([3.8, -0.25, 0])),
        ]
        for turn, gone in enumerate([("B", "C"), ("A", "D")]):
            tree.remove(gone)
            group = side(tree, "A")
            moves = [net.arcs[gone].animate.set_stroke(RED, width=4)]
            for name in SPOTS:
                color, shade = (BLUE, "#14305A") if name in group else (ORANGE, "#4A2A1A")
                moves.append(net.balls[name].animate.set_stroke(color, width=6).set_fill(shade, opacity=1))
            if turn == 0:
                moves.append(m.FadeIn(notes[0]))
            self.play(*moves, run_time=0.8)
            self.wait(0.5)
            across = [(a, b) for a, b in COSTS if (a in group) != (b in group)]
            moves = [net.arcs[arc].animate.set_stroke(AMBER, width=6) for arc in across]
            if turn == 0:
                moves.append(m.FadeIn(notes[1]))
            self.play(*moves, run_time=0.6)
            self.wait(0.7)
            best = min(across, key=COSTS.get)
            tree.append(best)
            total = sum(COSTS[arc] for arc in tree)
            fresh = words(f"costo {total}", size=36, color=GREEN).move_to(meter.get_center())
            self.play(*[net.arcs[arc].animate.set_stroke(GREEN if arc == best else MUTED, width=8 if arc == best else 3) for arc in across], m.FadeOut(meter), m.FadeIn(fresh), run_time=0.7)
            meter = fresh
            self.wait(0.5)
        assert total == cheapest() == 20 and len(side(tree, "A")) == 6
        self.play(*[net.balls[name].animate.set_stroke(GREEN, width=5).set_fill("#000000", opacity=1) for name in SPOTS], run_time=0.5)
        done = m.VGroup(
            words("cuando ningún cambio mejora, es el mínimo", size=28, color=GREEN).move_to([3.8, -1.05, 0]),
            words("el más barato que cruza siempre sirve:", size=28).move_to([3.8, -1.85, 0]),
            words("sobre eso trabajan Borůvka, Prim y Kruskal", size=28).move_to([3.8, -2.3, 0]),
        )
        self.play(m.FadeIn(done[0]))
        self.wait(0.7)
        self.play(m.FadeIn(done[1]), m.FadeIn(done[2]))
        self.wait(1.5)
        end = words("Partir en dos y cruzar por lo más barato", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
