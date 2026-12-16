import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

CENTER = -3.5
ROWS = {0: 1.9, 1: 0.85, 2: -0.2, 3: -1.25}


def level(size):
    return [""] if size == 0 else [word + letter for word in level(size - 1) for letter in "ab"]


WORDS = [word for size in range(4) for word in level(size)]


def spot(word):
    row = level(len(word))
    gap = 0.77 if len(word) == 3 else 1.1
    return [CENTER + (row.index(word) - (len(row) - 1) / 2) * gap, ROWS[len(word)], 0]


def light(word, color):
    return m.RoundedRectangle(width=0.7, height=0.56, corner_radius=0.12, color=color, fill_color=color, fill_opacity=0.35, stroke_width=3).move_to(spot(word)).set_z_index(1)


class Room(Piece):
    def construct(self):
        title = words("Un lenguaje es un conjunto de palabras", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        names = m.VGroup(*[tex(word or r"\lambda", size=32).move_to(spot(word)) for word in WORDS]).set_z_index(3)
        more = tex(r"\vdots", size=40, color=MUTED).move_to([CENTER, -2.05, 0])
        self.play(m.FadeIn(title), m.LaggedStart(*[m.FadeIn(name) for name in names], lag_ratio=0.05), run_time=1.3)
        self.play(m.FadeIn(more), run_time=0.4)
        starts = {word for word in WORDS if word.startswith("a")}
        closes = {word for word in WORDS if word.endswith("b")}
        shown = None

        def paint(chosen, color):
            nonlocal shown
            fresh = m.VGroup(*[light(word, color) for word in WORDS if word in chosen])
            changes = [m.LaggedStart(*[m.FadeIn(box) for box in fresh], lag_ratio=0.06)]
            if shown:
                changes.append(m.FadeOut(shown, run_time=0.3))
            shown = fresh
            return changes

        lines = [(starts, BLUE, r"L_1", "empiezan en $a$", 2.0), (closes, ORANGE, r"L_2", "terminan en $b$", 1.35), (starts & closes, GREEN, r"L_1 \cap L_2", "cumplen las dos", 0.7), (starts | closes, AMBER, r"L_1 \cup L_2", "cumplen al menos una", 0.05)]
        for chosen, color, name, reason, y in lines:
            row = m.VGroup(tex(name, size=40, color=color).move_to([2.2, y, 0]), words(reason, size=28, color=color).move_to([4.9, y, 0]))
            self.play(*paint(chosen, color), m.FadeIn(row), run_time=1)
            self.wait(0.8)
        self.play(m.FadeOut(shown), run_time=0.4)
        shown = None
        star = tex(r"L = \{a, bb\}", size=42).move_to([3.8, -0.85, 0])
        self.play(m.FadeIn(star))
        powers = [("L^0", {""}, r"\{\lambda\}"), ("L^1", {"a", "bb"}, r"\{a, bb\}"), ("L^2", {"aa", "abb", "bba"}, r"\{aa, abb, bba, bbbb\}"), ("L^3", {"aaa"}, r"\{aaa, aabb, \ldots\}")]
        line = None
        colors = [RED, ORANGE, AMBER, GREEN]
        for (name, chosen, listing), color in zip(powers, colors):
            fresh = tex(name + " = " + listing, size=38, color=color).move_to([3.8, -1.55, 0])
            if line:
                self.remove(line)
            self.add(fresh)
            line = fresh
            self.play(*[m.FadeIn(light(word, color)) for word in WORDS if word in chosen], run_time=0.7)
            self.wait(0.7)
        whole = tex(r"L^* = L^0 \cup L^1 \cup L^2 \cup \cdots", size=44, color=GREEN).move_to([3.8, -2.4, 0])
        self.play(m.FadeIn(whole))
        self.wait(1.2)
        end = words("La estrella junta todas las repeticiones, incluso ninguna", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
