import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK


class Tree:
    def __init__(self, left, spots, links, colors):
        self.nodes = {name: tex(text, size=40, color=colors.get(text, INK)).move_to([left + x, y, 0]) for name, (text, x, y) in spots.items()}
        self.lines = []
        for a, b in links:
            p, q = self.nodes[a].get_center(), self.nodes[b].get_center()
            reach = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
            ux, uy = (q[0] - p[0]) / reach, (q[1] - p[1]) / reach
            self.lines.append(m.Line([p[0] + 0.27 * ux, p[1] + 0.27 * uy, 0], [q[0] - 0.27 * ux, q[1] - 0.27 * uy, 0], color=MUTED, stroke_width=3))
        self.all = m.VGroup(*self.lines, *self.nodes.values())

    def value(self, name, number, color, side=0.42):
        x, y, _ = self.nodes[name].get_center()
        return tex(str(number), size=34, color=color).move_to([x + side, y + 0.2, 0])


class Room(Piece):
    def construct(self):
        title = words("Una misma cuenta con dos árboles", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        rules = tex(r"E \to E + E \mid E \times E \mid \text{número}", size=44).move_to([3.7, 2.0, 0])
        word = tex(r"2 + 3 \times 4", size=50, color=AMBER).move_to([3.7, 1.15, 0])
        self.play(m.FadeIn(title), m.FadeIn(rules), m.FadeIn(word))
        shade = {"+": BLUE, r"\times": ORANGE}
        first = Tree(-6.5, {"r": ("E", 1.0, 1.9), "a": ("E", 0.2, 0.7), "p": ("+", 1.0, 0.7), "b": ("E", 1.8, 0.7), "x": ("2", 0.2, -0.5), "c": ("E", 1.1, -0.5), "t": (r"\times", 1.8, -0.5), "d": ("E", 2.5, -0.5), "y": ("3", 1.1, -1.7), "z": ("4", 2.5, -1.7)},
                     [("r", "a"), ("r", "p"), ("r", "b"), ("a", "x"), ("b", "c"), ("b", "t"), ("b", "d"), ("c", "y"), ("d", "z")], shade)
        second = Tree(-3.1, {"r": ("E", 1.7, 1.9), "b": ("E", 0.9, 0.7), "t": (r"\times", 1.7, 0.7), "a": ("E", 2.5, 0.7), "z": ("4", 2.5, -0.5), "c": ("E", 0.2, -0.5), "p": ("+", 0.9, -0.5), "d": ("E", 1.6, -0.5), "x": ("2", 0.2, -1.7), "y": ("3", 1.6, -1.7)},
                      [("r", "b"), ("r", "t"), ("r", "a"), ("a", "z"), ("b", "c"), ("b", "p"), ("b", "d"), ("c", "x"), ("d", "y")], shade)
        self.play(m.LaggedStart(*[m.FadeIn(part) for part in first.all], lag_ratio=0.08), run_time=2)
        self.play(m.FadeIn(first.value("b", 12, GREEN)), run_time=0.6)
        one = first.value("r", 14, GREEN)
        self.play(m.FadeIn(one), run_time=0.6)
        self.wait(0.6)
        self.play(m.LaggedStart(*[m.FadeIn(part) for part in second.all], lag_ratio=0.08), run_time=2)
        self.play(m.FadeIn(second.value("b", 5, RED, -0.4)), run_time=0.6)
        self.play(m.FadeIn(second.value("r", 20, RED)), run_time=0.6)
        results = m.VGroup(tex("2 + (3 \\times 4) = 14", size=40, color=GREEN).move_to([3.7, 0.25, 0]), tex("(2 + 3) \\times 4 = 20", size=40, color=RED).move_to([3.7, -0.35, 0]))
        doubt = words("dos árboles: la gramática es ambigua", size=30, color=MUTED).move_to([3.7, -1.05, 0])
        self.play(m.FadeIn(results))
        self.play(m.FadeIn(doubt))
        self.wait(1.4)
        rest = [mob for mob in self.mobjects if mob not in (title, rules, word)]
        self.play(*[m.FadeOut(mob) for mob in rest], rules.animate.set_opacity(0.35), run_time=0.6)
        better = m.VGroup(tex(r"E \to E + T \mid T", size=40), tex(r"T \to T \times F \mid F", size=40), tex(r"F \to \text{número}", size=40)).arrange(m.DOWN, buff=0.2, aligned_edge=m.LEFT).move_to([3.7, -0.75, 0])
        fixed = words("con reglas separadas queda un solo árbol", size=28, color=MUTED).move_to([3.7, 0.4, 0])
        self.play(m.FadeIn(fixed), m.FadeIn(better))
        third = Tree(-5.4, {"r": ("E", 1.2, 2.0), "a": ("E", 0.2, 1.1), "p": ("+", 1.2, 1.1), "b": ("T", 2.6, 1.1), "t": ("T", 0.2, 0.2), "f": ("F", 0.2, -0.7), "x": ("2", 0.2, -1.6),
                            "c": ("T", 1.8, 0.2), "o": (r"\times", 2.6, 0.2), "d": ("F", 3.4, 0.2), "g": ("F", 1.8, -0.7), "y": ("3", 1.8, -1.6), "z": ("4", 3.4, -0.7)},
                     [("r", "a"), ("r", "p"), ("r", "b"), ("a", "t"), ("t", "f"), ("f", "x"), ("b", "c"), ("b", "o"), ("b", "d"), ("c", "g"), ("g", "y"), ("d", "z")], shade)
        self.play(m.LaggedStart(*[m.FadeIn(part) for part in third.all], lag_ratio=0.06), run_time=2.2)
        self.play(m.FadeIn(third.value("b", 12, GREEN)), run_time=0.5)
        self.play(m.FadeIn(third.value("r", 14, GREEN)), run_time=0.5)
        only = words("ahora el producto siempre se agrupa primero", size=28, color=GREEN).move_to([3.7, -2.1, 0])
        self.play(m.FadeIn(only))
        self.wait(1)
        end = words("El árbol decide el orden de la cuenta", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
