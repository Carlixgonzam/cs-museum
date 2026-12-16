import manimgx as m
from style import Net, Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, INK

SPOTS = {"s": (-5.5, 0.6), "a": (-6.3, 2.0), "e": (-4.1, 2.0), "c": (-2.7, 0.6), "d": (-4.1, -0.9), "b": (-1.3, -0.9)}
NEAR = {"s": "acd", "a": "", "c": "eb", "b": "d", "d": "c", "e": "s"}
SHADES = [AMBER, GREEN, BLUE]


class Room(Piece):
    def construct(self):
        title = words("Salir de $s$ en todas las direcciones", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        net = Net(SPOTS, [(a, b) for a, row in NEAR.items() for b in row])
        rows = {}
        for k, (name, row) in enumerate(NEAR.items()):
            line = m.VGroup(tex(name + ":", size=34, color=MUTED).move_to([2.1, 2.0 - 0.45 * k, 0]))
            for j, near in enumerate(row):
                line.add(tex(near, size=34).move_to([2.8 + 0.45 * j, 2.0 - 0.45 * k, 0]))
            rows[name] = line
        self.play(m.FadeIn(title), *[m.FadeIn(part) for part in (*net.parts(), *rows.values())])
        head = words("cola", size=26, color=MUTED).move_to([-6.4, -2.35, 0])
        rails = [m.Line([-5.9, y, 0], [-1.0, y, 0], color=MUTED, stroke_width=3) for y in (-2.0, -2.7)]
        self.play(m.FadeIn(head), *[m.FadeIn(rail) for rail in rails], run_time=0.5)

        def place(k):
            return [-5.5 + 0.65 * k, -2.35, 0]

        def ticket(name, k):
            color = SHADES[layer[name]]
            return m.VGroup(m.Square(side_length=0.52, color=color, fill_color=color, fill_opacity=0.3, stroke_width=3), tex(name, size=34)).move_to(place(k))

        def stamp(name):
            x, y = SPOTS[name]
            return tex(str(layer[name]), size=30, color=SHADES[layer[name]]).move_to([x - 0.5 if name in "sad" else x + 0.5, y + (-0.28 if name == "d" else 0.28), 0])

        queue, order, layer, parent, looked = [], [], {"s": 0}, {}, 0
        queue.append(("s", ticket("s", 0)))
        self.play(net.balls["s"].animate.set_stroke(AMBER, width=6), m.FadeIn(queue[0][1]), m.FadeIn(stamp("s")), run_time=0.6)
        shown = m.VGroup(words("salen:", size=28, color=MUTED).move_to([4.7, 2.0, 0]))
        self.play(m.FadeIn(shown), run_time=0.3)
        while queue:
            name, card = queue.pop(0)
            order.append(name)
            k = len(order) - 1
            box = m.Rectangle(width=2.3, height=0.42, color=AMBER, stroke_width=3).move_to([2.8, rows[name].get_center()[1] if name != "a" else rows["a"][0].get_center()[1], 0])
            self.play(card.animate.move_to([4.7 + 0.62 * (k % 3), 1.35 - 0.65 * (k // 3), 0]), *[other.animate.move_to(place(j)) for j, (_, other) in enumerate(queue)],
                      net.balls[name].animate.set_fill(SHADES[layer[name]], opacity=0.45), m.FadeIn(box), run_time=0.6)
            for near in NEAR[name]:
                looked += 1
                if near in layer:
                    self.play(net.arcs[(name, near)].animate.set_color(DIM), run_time=0.35)
                    continue
                layer[near], parent[near] = layer[name] + 1, name
                color = SHADES[layer[near]]
                queue.append((near, ticket(near, len(queue))))
                self.play(net.arcs[(name, near)].animate.set_color(color), net.balls[near].animate.set_stroke(color, width=6), m.FadeIn(queue[-1][1]), m.FadeIn(stamp(near)), run_time=0.5)
            self.play(m.FadeOut(box), run_time=0.2)
        assert "".join(order) == "sacdeb"
        rules = m.VGroup(
            words("se marca al entrar a la cola,", size=28).move_to([3.8, -1.0, 0]),
            words("así nadie entra dos veces", size=28).move_to([3.8, -1.45, 0]),
            words("el número es la distancia desde $s$", size=28, color=GREEN).move_to([3.8, -2.0, 0]),
            words(f"{len(order)} vértices y {looked} arcos, una vez: $O(n + m)$", size=28, color=AMBER).move_to([3.8, -2.6, 0]),
        )
        for rule in (m.VGroup(rules[0], rules[1]), rules[2], rules[3]):
            self.play(m.FadeIn(rule), run_time=0.6)
            self.wait(0.6)
        self.wait(0.9)
        end = words("Primero todo lo que está a un paso, después lo que está a dos", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
