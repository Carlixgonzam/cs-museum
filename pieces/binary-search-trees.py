import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, INK

KEYS = [50, 30, 70, 20, 40, 60, 80]
SPOTS = {50: (-3.5, 1.9), 30: (-5.2, 0.85), 70: (-1.8, 0.85), 20: (-6.05, -0.2), 40: (-4.35, -0.2), 60: (-2.65, -0.2), 80: (-0.95, -0.2)}
CHAIN = {key: (-6.3 + 0.93 * k, 2.1 - 0.75 * k) for k, key in enumerate(sorted(KEYS))}


class Room(Piece):
    def construct(self):
        title = words("Un árbol que se deja buscar", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        rule = m.VGroup(
            words("menores a la izquierda,", size=30, color=BLUE).move_to([3.8, 2.1, 0]),
            words("mayores a la derecha", size=30, color=ORANGE).move_to([3.8, 1.6, 0]),
        )
        self.play(m.FadeIn(title), m.FadeIn(rule))
        nodes, parent = {}, {}

        def node(key):
            return m.VGroup(m.Circle(radius=0.36, color=INK, fill_color="#000000", fill_opacity=1, stroke_width=3.5), tex(str(key), size=34)).set_z_index(3)

        def link(a, b, spots, color=MUTED, width=3):
            return m.Line([*spots[a], 0], [*spots[b], 0], color=color, stroke_width=width)

        lines, children = {}, {}
        for turn, key in enumerate(KEYS):
            at, way = None, []
            here = KEYS[0] if turn else None
            while here is not None:
                way.append(here)
                at, here = here, children.get((here, key > here))
            nodes[key] = node(key)
            if at is None:
                self.play(m.FadeIn(nodes[key].move_to([*SPOTS[key], 0])), run_time=0.6)
                continue
            children[(at, key > at)], parent[key] = key, at
            x, y = SPOTS[way[0]]
            nodes[key].move_to([x + (0.8 if key > way[0] else -0.8), y + 0.35, 0])
            self.play(m.FadeIn(nodes[key]), run_time=0.3)
            for stop in way[1:]:
                x, y = SPOTS[stop]
                self.play(nodes[key].animate.move_to([x + (0.8 if key > stop else -0.8), y + 0.25, 0]), run_time=0.35)
            lines[key] = link(at, key, SPOTS)
            self.play(nodes[key].animate.move_to([*SPOTS[key], 0]), m.FadeIn(lines[key]), run_time=0.4)
        self.wait(0.3)
        ask = words("¿está el 60?", size=30, color=AMBER).move_to([3.8, 0.75, 0])
        self.play(m.FadeIn(ask), run_time=0.5)
        steps = [("60 es mayor que 50", 50), ("60 es menor que 70", 70), ("aquí está, con 3 comparaciones", 60)]
        for k, (line, key) in enumerate(steps):
            color = GREEN if key == 60 else AMBER
            moves = [nodes[key][0].animate.set_stroke(color, width=7), m.FadeIn(words(line, size=28, color=color if key == 60 else INK).move_to([3.8, 0.2 - 0.5 * k, 0]))]
            if key in lines:
                moves.append(lines[key].animate.set_stroke(AMBER, width=6))
            self.play(*moves, run_time=0.6)
            self.wait(0.35)
        self.wait(0.4)
        same = words("las mismas llaves, pero ya ordenadas:", size=28, color=MUTED).move_to([3.8, -1.45, 0])
        self.play(m.FadeIn(same), *[m.FadeOut(line) for line in lines.values()], *[nodes[key][0].animate.set_stroke(INK, width=3.5) for key in (50, 70, 60)])
        self.play(*[nodes[key].animate.move_to([*CHAIN[key], 0]) for key in KEYS], run_time=1.2)
        ordered = sorted(KEYS)
        self.play(*[m.FadeIn(link(a, b, CHAIN, ORANGE, 4)) for a, b in zip(ordered, ordered[1:])], run_time=0.6)
        tall = words("ya no es un árbol: es una lista", size=28, color=ORANGE).move_to([3.8, -1.95, 0])
        self.play(m.FadeIn(tall))
        self.wait(0.7)
        million = words("un millón de llaves: 20 pasos o un millón", size=28, color=AMBER).move_to([3.8, -2.7, 0])
        self.play(m.FadeIn(million))
        self.wait(1.4)
        end = words("Buscar cuesta lo que mide el árbol de alto", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
