import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

CENTER, WIDTH = -3.55, 6.0
LEVELS = [2.05, 1.05, 0.05, -0.95, -1.95]


def spot(word):
    place = sum((1 if letter == "b" else 0) * 2 ** (len(word) - 1 - k) for k, letter in enumerate(word))
    return [CENTER - WIDTH / 2 + WIDTH * (place + 0.5) / 2 ** len(word), LEVELS[len(word)], 0]


def level(size):
    return [""] if size == 0 else [word + letter for word in level(size - 1) for letter in "ab"]


def branch(word, color=DIM, width=3):
    a, b = spot(word[:-1]), spot(word)
    reach = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5
    ux, uy = (b[0] - a[0]) / reach, (b[1] - a[1]) / reach
    end = 0.12 if len(word) == 4 else 0.28
    return m.Line([a[0] + 0.28 * ux, a[1] + 0.28 * uy, 0], [b[0] - end * ux, b[1] - end * uy, 0], color=color, stroke_width=width)


def leaf(word, color=INK):
    if len(word) == 4:
        return m.Dot(spot(word), radius=0.07, color=color)
    return tex(word or r"\lambda", size=34 if len(word) < 3 else 30, color=color).move_to(spot(word))


class Room(Piece):
    def construct(self):
        title = words("Todas las palabras con dos letras", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        letters = tex(r"\Sigma = \{a, b\}", size=48).move_to([3.8, 2.05, 0])
        root = leaf("", AMBER)
        empty = words("$\\lambda$ es la palabra vacía: no tiene letras", size=28, color=AMBER).move_to([3.8, 1.4, 0])
        self.play(m.FadeIn(title), m.FadeIn(letters))
        self.play(m.FadeIn(root), m.FadeIn(empty))
        self.wait(0.5)
        head = m.VGroup(words("largo", size=28, color=MUTED).move_to([2.7, 0.65, 0]), words("palabras", size=28, color=MUTED).move_to([4.9, 0.65, 0]))
        first = m.VGroup(tex("0", size=38).move_to([2.7, 0.15, 0]), tex("1", size=38, color=GREEN).move_to([4.9, 0.15, 0]))
        self.play(m.FadeIn(head), m.FadeIn(first))
        for size in (1, 2, 3, 4):
            row = level(size)
            y = 0.15 - 0.48 * size
            line = m.VGroup(tex(str(size), size=38).move_to([2.7, y, 0]), tex(str(2 ** size), size=38, color=GREEN).move_to([4.9, y, 0]))
            self.play(m.LaggedStart(*[m.FadeIn(m.VGroup(branch(word), leaf(word))) for word in row], lag_ratio=0.08), m.FadeIn(line), run_time=1.2)
            self.wait(0.2)
        rule = tex(r"\lvert \Sigma^n \rvert = 2^n", size=46, color=GREEN).move_to([3.8, -2.55, 0])
        self.play(m.FadeIn(rule))
        self.wait(0.8)
        path = ["a", "ab", "abb"]
        for word in path:
            self.play(m.FadeIn(branch(word, AMBER, 6)), m.FadeIn(leaf(word, AMBER).set_z_index(4)), run_time=0.6)
        sides = m.VGroup(tex(r"ab \cdot b = abb", size=38, color=AMBER).move_to([-5.0, -2.65, 0]), tex(r"b \cdot ab = bab", size=38, color=ORANGE).move_to([-2.1, -2.65, 0]))
        self.play(m.FadeIn(sides[0]))
        self.play(m.FadeIn(sides[1]), m.FadeIn(leaf("bab", ORANGE).set_z_index(4)))
        order = words("pegar dos palabras depende del orden", size=28, color=MUTED).move_to([-3.55, -3.25, 0])
        self.play(m.FadeIn(order))
        self.wait(1.2)
        end = words("Son infinitas palabras, y cada una es finita", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
