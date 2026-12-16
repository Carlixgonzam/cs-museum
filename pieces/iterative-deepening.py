import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

GOAL, TOP, DROP = 13, 1.75, 1.05
CENTER, WIDTH = -3.75, 5.4


def spot(node):
    depth = node.bit_length() - 1
    return [CENTER - WIDTH / 2 + WIDTH * (node - 2 ** depth + 0.5) / 2 ** depth, TOP - DROP * depth, 0]


def visit(node, limit, seen):
    seen.append(node)
    if node == GOAL:
        return True
    return node.bit_length() <= limit and any(visit(child, limit, seen) for child in (2 * node, 2 * node + 1))


class Room(Piece):
    def construct(self):
        title = words("Bajar un nivel más cada vez", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        links = [m.Line(spot(node // 2), spot(node), color=MUTED, stroke_width=2.5) for node in range(2, 16)]
        balls = [m.Circle(radius=0.21, color=GREEN if node == GOAL else MUTED, fill_color="#000000", fill_opacity=1, stroke_width=4).move_to(spot(node)).set_z_index(3) for node in range(1, 16)]
        idea = words("buscar en profundidad, pero con un límite", size=28).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title), *[m.FadeIn(part) for part in links + balls], m.FadeIn(idea))
        self.wait(0.5)
        times = [0, 0, 0, 0]
        marks = {}

        def count(depth):
            fresh = tex(rf"\times {times[depth]}", size=32, color=AMBER).move_to([-0.55, TOP - DROP * depth, 0])
            if depth in marks:
                self.remove(marks[depth])
            self.add(fresh)
            marks[depth] = fresh

        line, last = None, None
        for limit in range(4):
            y = TOP - DROP * limit - 0.42
            fresh = m.DashedLine([-6.75, y, 0], [-0.9, y, 0], color=RED, stroke_width=4)
            name = words(f"límite {limit}", size=32, color=RED).move_to([CENTER, -2.35, 0])
            self.play(*([m.FadeOut(line), m.FadeOut(last)] if line else []), m.FadeIn(fresh), m.FadeIn(name), run_time=0.5)
            line, last = fresh, name
            seen = []
            visit(1, limit, seen)
            lit = []
            for node in seen:
                glow = m.Circle(radius=0.21, color=BLUE, fill_color=BLUE, fill_opacity=1, stroke_width=4).move_to(spot(node)).set_z_index(4)
                self.play(m.FadeIn(glow), run_time=0.3 if limit < 2 else 0.2)
                lit.append(glow)
            for depth in range(limit + 1):
                times[depth] += 1
                count(depth)
            self.wait(0.45)
            if limit < 3:
                self.play(*[m.FadeOut(glow) for glow in lit], run_time=0.35)
        path, node = [], GOAL
        while node > 1:
            path.append(m.Line(spot(node // 2), spot(node), color=GREEN, stroke_width=8))
            node //= 2
        self.play(*[m.Create(part) for part in path[::-1]], run_time=0.8)
        doubt = words("lo de arriba se repite, ¿es un desperdicio?", size=28, color=AMBER).move_to([3.8, 1.45, 0])
        self.play(m.FadeIn(doubt))
        self.wait(0.8)
        wide, deep = 10, 5
        once = sum(wide ** k for k in range(1, deep + 1))
        again = sum((deep + 1 - k) * wide ** k for k in range(1, deep + 1))
        case = words(f"con {wide} hijos por nodo y la meta en el nivel {deep}:", size=28, color=MUTED).move_to([3.8, 0.75, 0])
        self.play(m.FadeIn(case))
        scale = 4.6 / again
        for text, total, color, y in (("en anchura", once, BLUE, 0.2), ("iterativa", again, ORANGE, -0.95)):
            bar = m.Rectangle(width=total * scale, height=0.32, color=color, fill_color=color, fill_opacity=0.75, stroke_width=0).move_to([1.45 + total * scale / 2, y - 0.5, 0])
            self.play(m.FadeIn(words(f"{text}: ${total:,}$ nodos".replace(",", r"\,"), size=28, color=color).move_to([3.8, y, 0])), m.FadeIn(bar), run_time=0.8)
            self.wait(0.3)
        more = words(f"solo {round(100 * (again / once - 1))}\\% más, y la memoria de una sola rama", size=28, color=GREEN).move_to([3.8, -2.15, 0])
        self.play(m.FadeIn(more))
        self.wait(1.4)
        end = words("Casi todo el árbol está en el último nivel", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
