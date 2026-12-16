import manimgx as m
from style import Piece, Tree, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK


class Room(Piece):
    def construct(self):
        title = words("Qué significa lo que está escrito", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        line = tex(r"x := (x + 1) \times 2", size=50).move_to([3.8, 2.05, 0])
        self.play(m.FadeIn(title), m.FadeIn(line))
        tree = Tree(-5.3, {"s": (":=", 1.0, 2.0), "v": ("x", 0.0, 0.9), "t": (r"\times", 2.0, 0.9), "p": ("+", 1.1, -0.2), "b": ("2", 2.9, -0.2), "x": ("x", 0.4, -1.3), "o": ("1", 1.8, -1.3)},
                    [("s", "v"), ("s", "t"), ("t", "p"), ("t", "b"), ("p", "x"), ("p", "o")], {":=": AMBER, r"\times": ORANGE, "+": BLUE})
        self.play(m.LaggedStart(*[m.FadeIn(part) for part in tree.all], lag_ratio=0.08), run_time=1.5)
        form = words("la sintaxis da el árbol", size=28, color=MUTED).move_to([3.8, 1.4, 0])
        self.play(m.FadeIn(form))
        self.wait(0.5)

        def memory(value, color=AMBER):
            return m.VGroup(words("memoria", size=28, color=MUTED).move_to([-5.6, -2.6, 0]), m.Rectangle(width=1.9, height=0.75, color=color, stroke_width=4).move_to([-3.5, -2.6, 0]), tex(f"x = {value}", size=42, color=color).move_to([-3.5, -2.6, 0]))

        store = memory(3)
        self.play(m.FadeIn(store))
        rules = [(r"\langle x, \sigma \rangle \Downarrow \sigma(x)", "una variable vale lo que diga la memoria", 0.65, INK), (r"\langle e_1 + e_2, \sigma \rangle \Downarrow n_1 + n_2", "una suma, la suma de sus partes", -0.55, BLUE), (r"\langle x := e, \sigma \rangle \Downarrow \sigma[x \mapsto n]", "una asignación cambia la memoria", -1.75, AMBER)]
        shown = [m.VGroup(tex(formula, size=38, color=color).move_to([3.8, y, 0]), words(reason, size=28, color=MUTED).move_to([3.8, y - 0.5, 0])) for formula, reason, y, color in rules]

        def climb(start, pace):
            marks = {"x": start, "o": 1, "p": start + 1, "b": 2, "t": 2 * (start + 1)}
            made = []
            for group, side, card in ((("x",), -0.4, 0), (("o", "b"), 0.4, None), (("p",), -0.4, 1), (("t",), 0.45, None)):
                fresh = [tree.value(name, marks[name], GREEN, side) for name in group]
                made += fresh
                extra = [m.FadeIn(shown[card])] if card is not None and shown[card] not in self.mobjects else []
                self.play(*[m.FadeIn(mark) for mark in fresh], *extra, run_time=pace)
                self.wait(pace / 2)
            return marks["t"], made

        result, marks = climb(3, 0.8)
        fresh = memory(result, GREEN)
        self.play(m.FadeIn(shown[2]), m.FadeOut(store), m.FadeIn(fresh), run_time=0.9)
        self.wait(0.8)
        again = words("otra vez", size=28, color=MUTED).move_to([-1.5, -2.6, 0])
        self.play(*[m.FadeOut(mark) for mark in marks], m.FadeIn(again), run_time=0.5)
        result, marks = climb(8, 0.45)
        last = memory(result, GREEN)
        self.play(m.FadeOut(fresh), m.FadeIn(last), run_time=0.7)
        self.wait(0.5)
        wrong = words("$x + \\times \\, 2$ no tiene árbol: no significa nada", size=28, color=RED).move_to([3.8, -3.1, 0])
        self.play(m.FadeIn(wrong))
        self.wait(1.2)
        end = words("El significado sube por el árbol, de las hojas a la raíz", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
