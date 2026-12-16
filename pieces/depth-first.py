import manimgx as m
from style import Net, Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

SPOTS = {"s": (-5.5, 0.6), "a": (-6.3, 2.0), "e": (-4.1, 2.0), "c": (-2.7, 0.6), "d": (-4.1, -0.9), "b": (-1.3, -0.9)}
NEAR = {"s": "acd", "a": "", "c": "eb", "b": "d", "d": "c", "e": "s"}


class Room(Piece):
    def construct(self):
        title = words("Seguir hasta el fondo y devolverse", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        net = Net(SPOTS, [(a, b) for a, row in NEAR.items() for b in row])
        rows, lines = {}, {}
        for k, (name, row) in enumerate(NEAR.items()):
            y = 2.0 - 0.45 * k
            rows[name] = y
            line = m.VGroup(tex(name + ":", size=34, color=MUTED).move_to([2.1, y, 0]))
            for j, near in enumerate(row):
                line.add(tex(near, size=34).move_to([2.8 + 0.45 * j, y, 0]))
            lines[name] = line
        self.play(m.FadeIn(title), *[m.FadeIn(part) for part in (*net.parts(), *lines.values())])
        head = words("llamadas abiertas", size=26, color=MUTED).move_to([-3.5, -1.85, 0])
        shown = words("llegan:", size=28, color=MUTED).move_to([4.7, 2.0, 0])
        self.play(m.FadeIn(head), m.FadeIn(shown), run_time=0.5)
        order, parent, open_cards = [], {}, []
        self.looked = 0

        def card(name, color):
            return m.VGroup(m.Square(side_length=0.52, color=color, fill_color=color, fill_opacity=0.3, stroke_width=3), tex(name, size=34))

        def visit(name):
            k = len(order)
            order.append(name)
            call = card(name, AMBER).move_to([-5.3 + 0.75 * len(open_cards), -2.45, 0])
            open_cards.append(call)
            mark = card(name, GREEN).move_to([4.7 + 0.62 * (k % 3), 1.35 - 0.65 * (k // 3), 0])
            moves = [net.balls[name].animate.set_stroke(AMBER, width=7), m.FadeIn(call), m.FadeIn(mark)]
            if name in parent:
                moves.append(net.arcs[(parent[name], name)].animate.set_color(AMBER))
            self.play(*moves, run_time=0.6)
            for j, near in enumerate(NEAR[name]):
                self.looked += 1
                ring = m.Circle(radius=0.21, color=AMBER, stroke_width=3).move_to([2.8 + 0.45 * j, rows[name], 0])
                self.play(m.FadeIn(ring), run_time=0.22)
                if near in order:
                    self.play(net.arcs[(name, near)].animate.set_color(RED), run_time=0.3)
                    self.play(net.arcs[(name, near)].animate.set_color(DIM), run_time=0.3)
                else:
                    parent[near] = name
                    visit(near)
                self.play(ring.animate.set_stroke(MUTED, width=2), run_time=0.15)
            moves = [net.balls[name].animate.set_stroke(GREEN, width=5), m.FadeOut(open_cards.pop())]
            if name in parent:
                moves.append(net.arcs[(parent[name], name)].animate.set_color(GREEN))
            self.play(*moves, run_time=0.45)

        visit("s")
        assert "".join(order) == "sacebd"
        rules = [
            m.VGroup(words("si el vecino ya está marcado, se sigue;", size=28).move_to([3.8, -1.0, 0]), words("si no hay más vecinos, se devuelve", size=28).move_to([3.8, -1.45, 0])),
            m.VGroup(words(r"llegó a $d$ por $s \to c \to b \to d$:", size=28, color=GREEN).move_to([3.8, -2.05, 0]), words("es un camino, pero no el más corto", size=28, color=GREEN).move_to([3.8, -2.5, 0])),
        ]
        for rule in rules:
            self.play(m.FadeIn(rule), run_time=0.6)
            self.wait(0.8)
        cost = words(f"{len(order)} vértices y {self.looked} arcos, una vez: $O(n + m)$", size=28, color=AMBER).move_to([3.8, -3.05, 0])
        self.play(m.FadeIn(cost))
        self.wait(1.4)
        end = words("La pila de llamadas es la cuerda para salir del laberinto", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
