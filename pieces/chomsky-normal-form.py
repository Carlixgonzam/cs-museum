import manimgx as m
from style import Piece, Tree, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK


class Room(Piece):
    def construct(self):
        title = words("Partir cada regla hasta que salga de a dos", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        before = tex(r"S \to aSb \mid ab", size=46).move_to([3.8, 2.05, 0])
        shade = {"a": BLUE, "b": ORANGE}
        first = Tree(-4.9, {"r": ("S", 1.4, 1.8), "a": ("a", 0.2, 0.5), "s": ("S", 1.4, 0.5), "b": ("b", 2.6, 0.5), "c": ("a", 0.8, -0.8), "d": ("b", 2.0, -0.8)},
                     [("r", "a"), ("r", "s"), ("r", "b"), ("s", "c"), ("s", "d")], shade)
        self.play(m.FadeIn(title), m.FadeIn(before))
        self.play(m.LaggedStart(*[m.FadeIn(part) for part in first.all], lag_ratio=0.08), run_time=1.3)
        wide = words("una regla abre tres ramas", size=28, color=MUTED).move_to([-3.5, -1.7, 0])
        self.play(m.FadeIn(wide))
        self.wait(0.9)
        steps = [(words("una variable para cada letra", size=28, color=MUTED), tex(r"A \to a \qquad B \to b", size=42), 1.25), (tex(r"S \to ASB \mid AB", size=42), None, 0.1), (words("y las reglas largas, por partes", size=28, color=MUTED), tex(r"S \to AT \mid AB \qquad T \to SB", size=42, color=GREEN), -0.6)]
        for top, low, y in steps:
            self.play(m.FadeIn(top.move_to([3.8, y, 0])), *([m.FadeIn(low.move_to([3.8, y - 0.58, 0]))] if low else []))
            self.wait(0.7)
        self.play(m.FadeOut(first.all), m.FadeOut(wide), run_time=0.5)
        second = Tree(-6.5, {"r": ("S", 1.8, 2.0), "a": ("A", 0.7, 1.05), "t": ("T", 2.9, 1.05), "s": ("S", 1.9, 0.1), "b": ("B", 4.3, 0.1), "c": ("A", 1.2, -0.85), "d": ("B", 2.6, -0.85),
                             "w": ("a", 0.7, 0.1), "x": ("a", 1.2, -1.8), "y": ("b", 2.6, -1.8), "z": ("b", 4.3, -0.85)},
                      [("r", "a"), ("r", "t"), ("t", "s"), ("t", "b"), ("s", "c"), ("s", "d"), ("a", "w"), ("c", "x"), ("d", "y"), ("b", "z")], shade)
        spots = second.nodes
        self.play(m.FadeIn(spots["r"]), run_time=0.4)
        count = 0
        shown = None

        def tally(color):
            nonlocal shown
            fresh = m.VGroup(words("pasos", size=30, color=MUTED), tex(str(count), size=48, color=color)).arrange(m.RIGHT, buff=0.3).move_to([-3.5, -2.75, 0])
            if shown:
                self.remove(shown)
            self.add(fresh)
            shown = fresh

        for top, left, right, lines in (("r", "a", "t", (0, 1)), ("t", "s", "b", (2, 3)), ("s", "c", "d", (4, 5))):
            count += 1
            tally(GREEN)
            ring = m.Circle(radius=0.28, color=GREEN, stroke_width=4).move_to(spots[top].get_center())
            self.play(m.FadeIn(ring), *[m.FadeIn(second.lines[k]) for k in lines], m.FadeIn(spots[left]), m.FadeIn(spots[right]), run_time=0.7)
            self.wait(0.2)
        for leaf, line in (("w", 6), ("x", 7), ("y", 8), ("z", 9)):
            count += 1
            tally(AMBER)
            self.play(m.FadeIn(second.lines[line]), m.FadeIn(spots[leaf]), run_time=0.5)
            self.wait(0.1)
        reason = m.VGroup(tex("(n - 1)", size=40, color=GREEN), words("que parten", size=28, color=GREEN), tex("+ \\ n", size=40, color=AMBER), words("que escriben", size=28, color=AMBER)).arrange(m.RIGHT, buff=0.2).move_to([3.8, -2.1, 0])
        rule = tex("2n - 1 = 2 \\cdot 4 - 1 = 7", size=44).move_to([3.8, -2.85, 0])
        self.play(m.FadeIn(reason))
        self.play(m.FadeIn(rule))
        self.wait(1.2)
        end = words("Con reglas de a dos, el árbol es binario y se sabe cuánto mide", size=34).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
