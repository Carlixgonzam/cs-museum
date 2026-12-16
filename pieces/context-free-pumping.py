import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK, DEEP

MIDDLE = -3.5


def tent(top, base, half, color, opacity):
    return m.Polygon([MIDDLE, top, 0], [MIDDLE - half, base, 0], [MIDDLE + half, base, 0], color=color, fill_color=color, fill_opacity=opacity, stroke_width=4)


def sign(text, x, y, color, size=38):
    return tex(text, size=size, color=color).move_to([x, y, 0])


class Room(Piece):
    def construct(self):
        title = words("Una variable que se repite en el mismo camino", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        outer, middle, inner = tent(2.1, -0.7, 2.7, MUTED, 0.1), tent(1.0, -0.7, 1.5, BLUE, 0.3), tent(0.1, -0.7, 0.6, AMBER, 0.45)
        tops = m.VGroup(sign("S", MIDDLE + 0.4, 2.1, INK), sign("A", MIDDLE + 0.4, 1.05, BLUE), sign("A", MIDDLE + 0.36, 0.15, AMBER)).set_z_index(5)
        base = m.VGroup(sign("u", MIDDLE - 2.1, -1.05, INK), sign("v", MIDDLE - 1.2, -1.05, BLUE), sign("w", MIDDLE, -1.05, AMBER), sign("x", MIDDLE + 1.2, -1.05, BLUE), sign("y", MIDDLE + 2.1, -1.05, INK))
        tall = words("si la palabra es larga, el árbol es alto", size=28, color=MUTED).move_to([3.8, 2.05, 0])
        self.play(m.FadeIn(title), m.FadeIn(outer), m.FadeIn(tops[0]), m.FadeIn(tall))
        twice = words("y en un camino largo alguna variable se repite", size=28, color=MUTED).move_to([3.8, 1.55, 0])
        self.play(m.FadeIn(middle), m.FadeIn(tops[1]), m.FadeIn(inner), m.FadeIn(tops[2]), m.FadeIn(twice))
        self.play(m.FadeIn(base))
        plain = tex("u", "v", "w", "x", "y", size=50).move_to([3.8, 0.85, 0])
        for k in (1, 3):
            plain[k].set_color(BLUE)
        plain[2].set_color(AMBER)
        self.play(m.FadeIn(plain))
        self.wait(0.9)
        swap = words("donde cabe la $A$ pequeña cabe la grande", size=28, color=BLUE).move_to([3.8, 0.2, 0])
        copy, seed = tent(0.1, -1.7, 1.35, BLUE, 0.4).set_z_index(2), tent(-0.75, -1.7, 0.6, AMBER, 0.5).set_z_index(3)
        low = m.VGroup(sign("v", MIDDLE - 0.95, -2.05, BLUE), sign("w", MIDDLE, -2.05, AMBER), sign("x", MIDDLE + 0.95, -2.05, BLUE), sign("A", MIDDLE + 0.36, -0.95, AMBER, 32)).set_z_index(5)
        self.play(m.FadeIn(swap), m.FadeOut(inner), m.FadeOut(base[2]), m.FadeIn(copy), m.FadeIn(seed), m.FadeIn(low), tops[2].animate.set_color(BLUE), run_time=1.3)
        pumped = tex("u", "v", "v", "w", "x", "x", "y", size=50).move_to([3.8, -0.5, 0])
        for k in (1, 2, 4, 5):
            pumped[k].set_color(BLUE)
        pumped[3].set_color(AMBER)
        self.play(m.FadeIn(pumped))
        both = words("crecen dos trozos, los dos a la vez", size=28, color=GREEN).move_to([3.8, -1.1, 0])
        self.play(m.FadeIn(both))
        self.wait(1.1)
        rest = [mob for mob in self.mobjects if mob not in (title, tall, twice, plain, swap, pumped, both)]
        self.play(*[m.FadeOut(mob) for mob in rest], run_time=0.5)
        side = 0.56
        left = MIDDLE - 4.5 * side
        shades = {"a": BLUE, "b": GREEN, "c": ORANGE}
        cells = m.VGroup()
        for k, letter in enumerate("aaabbbccc"):
            spot = [left + side * (k + 0.5), 1.2, 0]
            cells.add(m.VGroup(m.Square(side_length=side, color=MUTED, stroke_width=2).move_to(spot), tex(letter, size=38, color=shades[letter]).move_to(spot)))
        name = tex("a^n b^n c^n", size=46).move_to([MIDDLE, 2.05, 0])
        window = m.Rectangle(width=3 * side, height=0.74, color=AMBER, stroke_width=5).move_to([left + 1.5 * side, 1.2, 0]).set_z_index(4)
        tag = tex("vwx", size=36, color=AMBER).move_to([left + 1.5 * side, 0.6, 0])
        self.play(m.FadeIn(name), m.FadeIn(cells))
        self.play(m.FadeIn(window), m.FadeIn(tag))
        self.play(window.animate.shift([6 * side, 0, 0]), tag.animate.shift([6 * side, 0, 0]), run_time=2.4)
        self.play(window.animate.shift([-4 * side, 0, 0]), tag.animate.shift([-4 * side, 0, 0]), run_time=1.4)
        reach = words("esa parte es corta: nunca toca $a$ y $c$ a la vez", size=28, color=AMBER).move_to([MIDDLE, -0.1, 0])
        self.play(m.FadeIn(reach))
        counts = m.VGroup(*[tex(f"{letter}: {before} \\to {after}", size=40, color=shades[letter]) for letter, before, after in (("a", 3, 4), ("b", 3, 4), ("c", 3, 3))]).arrange(m.RIGHT, buff=0.6).move_to([MIDDLE, -1.05, 0])
        self.play(m.FadeIn(counts))
        stuck = words("una de las tres se queda atrás", size=30, color=RED).move_to([MIDDLE, -1.85, 0])
        self.play(m.FadeIn(stuck))
        self.wait(1.2)
        end = words("Sin contexto se pueden emparejar dos cantidades, pero no tres", size=34).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
