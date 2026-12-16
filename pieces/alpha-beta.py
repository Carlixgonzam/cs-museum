import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

ROOT = (-3.5, 1.9)
MIDDLES = [(-5.75, 0.35), (-3.5, 0.35), (-1.25, 0.35)]
LEAVES = [[3, 12, 8], [2, 4, 6], [14, 5, 2]]


def leaf(side, k):
    return [MIDDLES[side][0] + 0.68 * (k - 1), -1.45, 0]


def triangle(spot, up, color):
    x, y = spot
    tip = 0.36 if up else -0.36
    return m.Polygon([x, y + tip, 0], [x - 0.42, y - tip, 0], [x + 0.42, y - tip, 0], color=color, fill_color="#000000", fill_opacity=1, stroke_width=4).set_z_index(2)


def branch(a, b, color=MUTED, width=3):
    return m.Line([a[0], a[1], 0], [b[0], b[1], 0], color=color, stroke_width=width)


class Room(Piece):
    def construct(self):
        title = words("Ramas que no vale la pena mirar", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        players = m.VGroup(words("MAX escoge el mayor", size=28, color=BLUE).move_to([3.8, 2.1, 0]), words("MIN responde con el menor", size=28, color=ORANGE).move_to([3.8, 1.6, 0]))
        lines = [branch((ROOT[0], ROOT[1] - 0.36), (x, y + 0.36)) for x, y in MIDDLES]
        twigs = [[branch((MIDDLES[i][0], MIDDLES[i][1] - 0.36), (leaf(i, k)[0], leaf(i, k)[1] + 0.3)) for k in range(3)] for i in range(3)]
        shapes = [triangle(ROOT, True, BLUE), *[triangle(spot, False, ORANGE) for spot in MIDDLES]]
        self.play(m.FadeIn(title), m.FadeIn(players), *[m.FadeIn(part) for part in (*lines, *shapes)], *[m.FadeIn(twig) for row in twigs for twig in row])
        marks = {}

        def note(name, text, spot, color, size=34):
            fresh = tex(text, size=size, color=color).move_to([*spot, 0]).set_z_index(5)
            if name in marks:
                self.remove(marks[name])
            self.add(fresh)
            marks[name] = fresh

        def alpha(text):
            note("alpha", r"\alpha = " + text, (3.8, 0.85), AMBER, 48)

        alpha(r"-\infty")
        meaning = words("lo mejor que MAX ya tiene asegurado", size=28, color=AMBER).move_to([3.8, 0.3, 0])
        self.play(m.FadeIn(meaning))
        self.wait(0.5)

        def look(i, k, pace=0.5):
            x, y, _ = leaf(i, k)
            self.play(m.FadeIn(tex(str(LEAVES[i][k]), size=40).move_to([x, y, 0])), twigs[i][k].animate.set_color(INK), run_time=pace)

        def value(i, text, color=ORANGE):
            x, y = MIDDLES[i]
            note(f"v{i}", text, (x - 0.82 if i == 0 else x + 0.82, y + 0.05), color)

        for k in range(3):
            look(0, k)
            value(0, r"\le 3")
            self.wait(0.15)
        value(0, "3")
        note("root", r"\ge 3", (ROOT[0] + 0.85, ROOT[1] + 0.1), BLUE)
        alpha("3")
        self.wait(0.9)
        look(1, 0, 0.7)
        value(1, r"\le 2")
        self.wait(0.4)
        why = m.VGroup(words("aquí MIN saca 2 o menos, y MAX ya tiene 3:", size=28, color=RED).move_to([3.8, -0.45, 0]), words("no va a venir por este lado", size=28, color=RED).move_to([3.8, -0.95, 0]))
        self.play(m.FadeIn(why))
        self.wait(0.6)
        cuts = []
        for k in (1, 2):
            x, y, _ = leaf(1, k)
            top = MIDDLES[1]
            middle = [(top[0] + x) / 2, (top[1] - 0.36 + y + 0.3) / 2]
            cuts += [m.Line([middle[0] - 0.17, middle[1] - 0.1, 0], [middle[0] + 0.17, middle[1] + 0.1, 0], color=RED, stroke_width=7), tex("?", size=40, color=RED).move_to([x, y, 0])]
        self.play(*[m.FadeIn(cut) for cut in cuts], twigs[1][1].animate.set_color(DIM), twigs[1][2].animate.set_color(DIM), run_time=0.8)
        self.wait(0.8)
        for k, bound in enumerate((r"\le 14", r"\le 5", "2")):
            look(2, k, 0.6)
            value(2, bound)
            self.wait(0.45)
        note("root", "3", (ROOT[0] + 0.7, ROOT[1] + 0.1), GREEN, 44)
        best = branch((ROOT[0], ROOT[1] - 0.36), (MIDDLES[0][0], MIDDLES[0][1] + 0.36), GREEN, 8)
        self.play(m.FadeIn(best))
        count = words("se miraron 7 hojas de 9, y la respuesta es la misma", size=28, color=GREEN).move_to([-3.5, -2.35, 0])
        self.play(m.FadeIn(count))
        self.wait(0.7)
        order = words("si las buenas jugadas van primero:", size=28, color=MUTED).move_to([3.8, -1.75, 0])
        gain = tex(r"O(b^m) \ \to \ O(b^{m/2})", size=46).move_to([3.8, -2.4, 0])
        self.play(m.FadeIn(order), m.FadeIn(gain))
        self.wait(1.3)
        end = words("Podar no cambia la jugada, solo el trabajo de encontrarla", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
