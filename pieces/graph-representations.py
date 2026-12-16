import manimgx as m
from style import Net, Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, INK

SPOTS = {"s": (-5.5, 0.9), "a": (-6.3, 2.1), "e": (-4.1, 2.1), "c": (-2.7, 0.9), "d": (-4.1, -0.3), "b": (-1.3, -0.3)}
NEAR = {"s": "acd", "a": "", "c": "eb", "b": "d", "d": "c", "e": "s"}
NAMES = "sabcde"
SIDE = 0.42


class Room(Piece):
    def construct(self):
        title = words("El mismo grafo, guardado de dos formas", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        pairs = [(a, b) for a in NAMES for b in NEAR[a]]
        net = Net(SPOTS, pairs)
        self.play(m.FadeIn(title), *[m.FadeIn(part) for part in net.parts()])

        def cell(a, b):
            return [1.35 + SIDE * NAMES.index(b), 1.45 - SIDE * NAMES.index(a), 0]

        def slot(a, j):
            return [5.35 + 0.48 * j, 1.45 - SIDE * NAMES.index(a), 0]

        grid = m.VGroup(*[m.Square(side_length=SIDE, color=MUTED, stroke_width=2).move_to(cell(a, b)) for a in NAMES for b in NAMES])
        zeros = {(a, b): tex("0", size=26, color=DIM).move_to(cell(a, b)) for a in NAMES for b in NAMES}
        side = [tex(a, size=34, color=MUTED).move_to([1.35 - SIDE, cell(a, a)[1], 0]) for a in NAMES]
        top = [tex(b, size=34, color=MUTED).move_to([cell(b, b)[0], 1.45 + SIDE, 0]) for b in NAMES]
        heads = [words("matriz", size=28, color=BLUE).move_to([2.4, 2.4, 0]), words("listas", size=28, color=GREEN).move_to([5.6, 2.4, 0])]
        starts = [tex(a + ":", size=32, color=MUTED).move_to([4.75, slot(a, 0)[1], 0]) for a in NAMES]
        self.play(*[m.FadeIn(part) for part in (grid, *zeros.values(), *side, *top, *heads, *starts)])
        ones, notes = {}, {}
        for a, b in pairs:
            ones[(a, b)] = m.VGroup(m.Square(side_length=SIDE, color=BLUE, fill_color=BLUE, fill_opacity=0.45, stroke_width=2), tex("1", size=28)).move_to(cell(a, b)).set_z_index(2)
            notes[(a, b)] = tex(b, size=32, color=GREEN).move_to(slot(a, NEAR[a].index(b)))
            notes[(a, b)].shift([0, (notes[(a, b)].height - tex("a", size=32).height) / 2, 0])
            self.play(net.arcs[(a, b)].animate.set_color(AMBER), m.FadeIn(ones[(a, b)]), m.FadeOut(zeros[(a, b)]), m.FadeIn(notes[(a, b)]), run_time=0.35)
            self.play(net.arcs[(a, b)].animate.set_color(MUTED), run_time=0.12)
        self.wait(0.4)
        first = words("¿hay arco de $s$ a $d$?", size=30, color=AMBER).move_to([-3.5, -1.25, 0])
        eye = m.Square(side_length=SIDE + 0.06, color=AMBER, stroke_width=6).move_to(cell("s", "d")).set_z_index(5)
        ring = m.Circle(radius=0.23, color=AMBER, stroke_width=5).move_to(slot("s", 0)).set_z_index(5)
        self.play(m.FadeIn(first), m.FadeIn(eye), m.FadeIn(ring), net.arcs[("s", "d")].animate.set_color(AMBER))
        for j in (1, 2):
            self.play(ring.animate.move_to(slot("s", j)), run_time=0.4)
        replies = [words("1 casilla", size=28, color=BLUE).move_to([2.4, -1.25, 0]), words("3 vecinos", size=28, color=GREEN).move_to([5.6, -1.25, 0])]
        self.play(*[m.FadeIn(one) for one in replies])
        self.wait(0.6)
        second = words("¿cuáles son los vecinos de $c$?", size=30, color=ORANGE).move_to([-3.5, -1.85, 0])
        self.play(m.FadeOut(ring), net.arcs[("s", "d")].animate.set_color(MUTED), m.FadeIn(second), eye.animate.set_stroke(ORANGE).move_to(cell("c", "s")), run_time=0.5)
        for b in NAMES[1:]:
            moves = [eye.animate.move_to(cell("c", b))]
            if b in NEAR["c"]:
                moves.append(net.arcs[("c", b)].animate.set_color(ORANGE))
            self.play(*moves, run_time=0.25)
        replies = [words("6 casillas", size=28, color=BLUE).move_to([2.4, -1.85, 0]), words("2 vecinos", size=28, color=GREEN).move_to([5.6, -1.85, 0])]
        self.play(m.FadeOut(eye), *[m.FadeIn(one) for one in replies])
        self.wait(0.6)
        assert len(NAMES) ** 2 == 36 and len(NAMES) + len(pairs) == 14
        third = words("¿cuánto espacio ocupa?", size=30).move_to([-3.5, -2.45, 0])
        replies = [tex("n^2 = 36", size=34, color=BLUE).move_to([2.4, -2.45, 0]), tex("n + m = 14", size=34, color=GREEN).move_to([5.6, -2.45, 0])]
        self.play(m.FadeIn(third), *[m.FadeIn(one) for one in replies])
        self.wait(0.9)
        last = words("con un millón de vértices y cinco arcos en cada uno: $10^{12}$ contra $6 \\cdot 10^6$", size=28, color=MUTED).move_to([0, -3.2, 0])
        self.play(m.FadeIn(last))
        self.wait(1.6)
        end = words("Si hay pocos arcos, conviene anotar solo los que hay", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
