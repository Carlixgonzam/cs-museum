import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

SPOTS = {"A": (-6.4, 0), "B": (-4.5, 1.6), "C": (-4.5, -1.6), "D": (-2.4, 1.6), "E": (-2.4, -1.6), "F": (-0.5, 0)}
ARCS = {("A", "B"): 4, ("A", "C"): 2, ("C", "B"): 1, ("B", "D"): 5, ("C", "D"): 8, ("C", "E"): 10, ("D", "E"): 2, ("D", "F"): 6, ("E", "F"): 3}
SHIFTS = {("C", "B"): 0.28, ("D", "E"): 0.28, ("C", "D"): 0.3}


class Room(Piece):
    def construct(self):
        title = words("El camino más corto desde A", size=36, color=MUTED).to_edge(m.UP, buff=0.5)

        def arc(a, b, color=MUTED, width=4):
            return m.Arrow([*SPOTS[a], 0], [*SPOTS[b], 0], buff=0.4, color=color, stroke_width=width, tip_length=0.2, max_tip_length_to_length_ratio=0.2)

        def toll(a, b):
            (x, y), (u, v) = SPOTS[a], SPOTS[b]
            length, gap = math.dist((x, y), (u, v)), SHIFTS.get((a, b), 0.28)
            return tex(str(ARCS[(a, b)]), size=32, color=MUTED).move_to([(x + u) / 2 - gap * (v - y) / length, (y + v) / 2 + gap * (u - x) / length, 0])

        arcs = {pair: arc(*pair) for pair in ARCS}
        balls = {name: m.Circle(radius=0.38, color=MUTED, fill_color="#000000", fill_opacity=1, stroke_width=4).move_to([*spot, 0]).set_z_index(2) for name, spot in SPOTS.items()}
        letters = [tex(rf"\mathrm{{{name}}}", size=36).move_to([*spot, 0]).set_z_index(4) for name, spot in SPOTS.items()]
        rows = {name: 1.35 - 0.52 * k for k, name in enumerate(SPOTS)}
        head = m.VGroup(words("vértice", size=26, color=MUTED).move_to([2.0, 1.9, 0]), words("distancia", size=26, color=MUTED).move_to([3.8, 1.9, 0]), words("viene de", size=26, color=MUTED).move_to([5.6, 1.9, 0]))
        rule = m.Line([1.2, 1.65, 0], [6.4, 1.65, 0], color=DIM, stroke_width=2)
        names = {name: tex(rf"\mathrm{{{name}}}", size=34).move_to([2.0, y, 0]) for name, y in rows.items()}
        self.play(m.FadeIn(title), *[m.FadeIn(part) for part in (*arcs.values(), *balls.values(), *letters, *[toll(*pair) for pair in ARCS])])
        cost, parent, shown = {name: math.inf for name in SPOTS}, {}, {}

        def write(name, color=INK):
            if name in shown:
                self.remove(shown[name])
            far = r"\infty" if cost[name] == math.inf else str(cost[name])
            line = m.VGroup(tex(far, size=36, color=color).move_to([3.8, rows[name], 0]))
            if name in parent:
                line.add(tex(rf"\mathrm{{{parent[name]}}}", size=34, color=color).move_to([5.6, rows[name], 0]))
            shown[name] = line
            self.add(line)

        cost["A"] = 0
        self.play(m.FadeIn(head), m.FadeIn(rule), *[m.FadeIn(name) for name in names.values()])
        for name in SPOTS:
            write(name)
        tip = words("se toma el más cercano que falta", size=28, color=AMBER).move_to([3.8, -2.0, 0])
        ask = words("¿por él se llega más barato?", size=28, color=BLUE).move_to([3.8, -2.5, 0])
        self.play(m.FadeIn(tip), m.FadeIn(ask))
        self.wait(0.5)
        left, live = set(SPOTS), {}
        while left:
            here = min(left, key=cost.get)
            left.discard(here)
            self.play(balls[here].animate.set_stroke(AMBER, width=7), names[here].animate.set_color(AMBER), run_time=0.45)
            for a, b in ARCS:
                if a != here:
                    continue
                new = cost[a] + ARCS[(a, b)]
                flash = arc(a, b, BLUE, 8)
                self.play(m.FadeIn(flash), run_time=0.3)
                if new < cost[b]:
                    past = cost[b]
                    cost[b], parent[b] = new, a
                    write(b, BLUE)
                    if past < math.inf:
                        drop = tex(rf"{past} \to {new}", size=34, color=BLUE).move_to([*SPOTS[b], 0]).shift([1.2, 0, 0] if b == "F" else [0, 0.68 if SPOTS[b][1] >= 0 else -0.68, 0])
                        self.play(m.FadeIn(drop), run_time=0.25)
                        self.wait(0.55)
                        self.play(m.FadeOut(drop), run_time=0.25)
                    if b in live:
                        self.remove(live[b])
                    live[b] = arc(a, b, GREEN, 5)
                    self.add(live[b])
                    self.wait(0.2)
                    write(b)
                self.remove(flash)
            balls[here].set_stroke(GREEN, width=5)
            names[here].set_color(GREEN)
            write(here, GREEN)
            self.wait(0.15)
        self.wait(0.4)
        self.play(m.FadeOut(tip), m.FadeOut(ask), *[arcs[pair].animate.set_color(DIM) for pair in ARCS if parent.get(pair[1]) != pair[0]], run_time=0.6)
        back, name = ["F"], "F"
        while name != "A":
            name = parent[name]
            back.append(name)
        way = tex(r" \to ".join(rf"\mathrm{{{name}}}" for name in back[::-1]), size=38, color=GREEN).move_to([-3.45, -2.75, 0])
        close = m.VGroup(
            words("cerrado uno, nada lo puede mejorar:", size=28).move_to([3.8, -2.0, 0]),
            words("todo lo que falta queda igual o más lejos", size=28).move_to([3.8, -2.45, 0]),
            words("(si hay arcos negativos, esto falla)", size=28, color=RED).move_to([3.8, -2.95, 0]),
        )
        self.play(m.FadeIn(way), m.FadeIn(close))
        self.wait(1.8)
        end = words("El más cercano que falta ya tiene su distancia definitiva", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
