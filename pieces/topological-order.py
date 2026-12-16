import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

SPOTS = {"masa": (-6.0, 2.0), "parrilla": (-3.9, 2.0), "rallar": (-1.4, 1.35), "armar": (-6.0, 0.9), "asar": (-4.6, -0.05), "queso": (-2.6, -0.05), "chocolate": (-5.4, -1.15), "servir": (-1.6, -1.15)}
NEXT = {"chocolate": ["servir"], "masa": ["armar"], "armar": ["asar"], "parrilla": ["asar"], "asar": ["queso"], "rallar": ["queso"], "queso": ["servir"], "servir": []}
ORDER = ["chocolate", "masa", "parrilla", "rallar"]
ROW, GAP = -2.85, 1.6


class Room(Piece):
    def construct(self):
        title = words("Arepa con queso y chocolate: ¿qué va primero?", size=36, color=MUTED).to_edge(m.UP, buff=0.5)

        def card(name, color):
            label = words(name, size=26)
            return m.VGroup(m.Rectangle(width=label.width + 0.34, height=0.5, color=color, fill_color="#000000", fill_opacity=1, stroke_width=3.5), label).set_z_index(3)

        cards = {name: card(name, MUTED).move_to([*spot, 0]) for name, spot in SPOTS.items()}

        def edge(name, dx, dy):
            x, y = SPOTS[name]
            wide, tall = cards[name][0].width / 2 + 0.06, 0.31
            scale = min(wide / abs(dx) if dx else 99, tall / abs(dy) if dy else 99)
            return [x + scale * dx, y + scale * dy, 0]

        arcs = {}
        for a, row in NEXT.items():
            for b in row:
                dx, dy = SPOTS[b][0] - SPOTS[a][0], SPOTS[b][1] - SPOTS[a][1]
                arcs[(a, b)] = m.Arrow(edge(a, dx, dy), edge(b, -dx, -dy), buff=0, color=MUTED, stroke_width=4, tip_length=0.18, max_tip_length_to_length_ratio=0.35)
        self.play(m.FadeIn(title), *[m.FadeIn(part) for part in (*cards.values(), *arcs.values())])
        rules = [
            m.VGroup(words("una flecha dice qué va antes", size=28, color=MUTED).move_to([3.8, 2.1, 0])),
            m.VGroup(words("se recorre en profundidad, y una tarea", size=28).move_to([3.8, 1.4, 0]), words("termina cuando todo lo que sigue terminó", size=28).move_to([3.8, 0.95, 0])),
            m.VGroup(words("la que termina se pone adelante", size=28, color=GREEN).move_to([3.8, 0.25, 0]), words("de las que ya estaban", size=28, color=GREEN).move_to([3.8, -0.2, 0])),
        ]
        self.play(m.FadeIn(rules[0]), run_time=0.5)
        self.wait(0.6)
        self.play(m.FadeIn(rules[1]), run_time=0.5)
        self.wait(0.3)
        done, seen, chips = [], set(), {}
        total = len(SPOTS)

        def slot(k):
            return [GAP * (k - (total - 1) / 2), ROW, 0]

        def visit(name):
            seen.add(name)
            self.play(cards[name][0].animate.set_stroke(AMBER, width=6), run_time=0.4)
            for near in NEXT[name]:
                if near in seen:
                    self.play(arcs[(name, near)].animate.set_color(DIM), run_time=0.25)
                else:
                    self.play(arcs[(name, near)].animate.set_color(AMBER), run_time=0.25)
                    visit(near)
            done.append(name)
            chips[name] = card(name, GREEN).move_to([*SPOTS[name], 0]).set_z_index(5)
            moves = [cards[name][0].animate.set_stroke(GREEN, width=4), chips[name].animate.move_to(slot(total - len(done)))]
            if len(done) == 1:
                moves.append(m.FadeIn(rules[2]))
            self.add(chips[name])
            self.play(*moves, run_time=0.7)

        for name in ORDER:
            if name not in seen:
                visit(name)
        ranks = {name: k for k, name in enumerate(done[::-1])}
        assert all(ranks[a] < ranks[b] for a, b in arcs)
        self.wait(0.3)
        bows = []
        for a, b in arcs:
            start, end = slot(ranks[a]), slot(ranks[b])
            far = ranks[b] - ranks[a]
            high = 0.28 + 0.1 * far
            x1, x2, y = start[0] + 0.15, end[0] - 0.15, ROW + 0.3
            spots = [[x1 + (x2 - x1) * t / 30, y + high * 4 * (t / 30) * (1 - t / 30), 0] for t in range(31)]
            line = m.VMobject(color=AMBER, stroke_width=3.5).set_points_as_corners(spots)
            tip = m.Arrow(spots[-4], spots[-1], buff=0, color=AMBER, stroke_width=3.5, tip_length=0.15, max_tip_length_to_length_ratio=0.9)
            bows += [line, tip]
        self.play(*[m.FadeIn(bow) for bow in bows], run_time=0.8)
        self.wait(0.8)
        last = m.VGroup(words("si las flechas dan una vuelta,", size=28, color=RED).move_to([3.8, -0.9, 0]), words("nadie puede ir primero: no hay orden", size=28, color=RED).move_to([3.8, -1.35, 0]))
        self.play(m.FadeIn(last))
        self.wait(1.6)
        end = words("En fila, todas las flechas van hacia adelante", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
