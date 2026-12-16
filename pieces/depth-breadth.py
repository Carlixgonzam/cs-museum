import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

GOALS = {6, 11}
CENTER, WIDTH = -3.5, 5.9


def search(newest):
    margin, opened, sizes = [1], [], [1]
    while margin:
        node = margin.pop(-1 if newest else 0)
        opened.append(node)
        if node in GOALS:
            break
        if node < 8:
            margin += [2 * node + 1, 2 * node] if newest else [2 * node, 2 * node + 1]
        sizes.append(len(margin))
    return opened, max(sizes)


class Room(Piece):
    def construct(self):
        title = words("Dos maneras de recorrer un árbol", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        self.play(m.FadeIn(title), run_time=0.6)
        plans = [("en anchura: sale el que llegó primero", False, BLUE, 1.95, (1.75, 1.2, 0.65)), ("en profundidad: sale el que llegó último", True, ORANGE, -0.95, (-0.35, -0.9, -1.45))]
        for name, newest, color, top, levels in plans:
            def spot(node):
                depth = node.bit_length() - 1
                across = node - 2 ** depth
                return [CENTER - WIDTH / 2 + WIDTH * (across + 0.5) / 2 ** depth, top - 0.62 * depth, 0]

            def link(node, shade=MUTED, width=2.5):
                return m.Line(spot(node // 2), spot(node), color=shade, stroke_width=width)

            def ball(node, shade, fill):
                return m.Circle(radius=0.17, color=shade, fill_color=fill, fill_opacity=1, stroke_width=3).move_to(spot(node)).set_z_index(3)

            label = words(name, size=28, color=color).move_to([3.8, levels[0], 0])
            self.play(*[m.FadeIn(link(node)) for node in range(2, 16)], *[m.FadeIn(ball(node, GREEN if node in GOALS else MUTED, "#000000")) for node in range(1, 16)], m.FadeIn(label), run_time=0.8)
            self.wait(0.4)
            opened, widest = search(newest)
            for k, node in enumerate(opened):
                number = tex(str(k + 1), size=24).move_to(spot(node)).set_z_index(5)
                self.play(m.FadeIn(ball(node, color, color).set_z_index(4)), m.FadeIn(number), run_time=0.35)
                self.wait(0.15)
            path, node = [], opened[-1]
            while node > 1:
                path.append(node)
                node //= 2
            found = words(f"llega a una meta en {len(path)} pasos", size=30, color=GREEN).move_to([3.8, levels[1], 0])
            self.play(*[m.Create(link(node, GREEN, 8)) for node in path[::-1]], m.FadeIn(found), run_time=0.8)
            room = words(f"lo más que tuvo en el margen: {widest} nodos", size=28, color=color).move_to([3.8, levels[2], 0])
            self.play(m.FadeIn(room), run_time=0.6)
            self.wait(0.5)
        memory = words("con $b$ hijos por nodo y profundidad $m$:", size=28, color=MUTED).move_to([3.8, -2.2, 0])
        sizes = m.VGroup(tex("O(b^m)", size=42, color=BLUE).move_to([2.6, -2.8, 0]), words("contra", size=28, color=MUTED).move_to([3.9, -2.8, 0]), tex("O(bm)", size=42, color=ORANGE).move_to([5.1, -2.8, 0]))
        self.play(m.FadeIn(memory), m.FadeIn(sizes))
        self.wait(1.4)
        end = words("Una da el camino más corto; la otra ahorra memoria", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
