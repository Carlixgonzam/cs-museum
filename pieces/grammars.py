import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

STEPS = [("S", 0, 0), ("SS", 0, 1), ("(S)S", 1, 1), ("((S))S", 2, 2), ("(())S", 4, 1), ("(())(S)", 5, 2), ("(())()", None, None)]
LEFT, GROUND, SIDE = -5.35, -3.05, 0.62


class Room(Piece):
    def construct(self):
        title = words("Reescribir hasta que no queden variables", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        rules = m.VGroup(tex(r"S \to SS", size=44).move_to([3.8, 2.0, 0]), tex(r"S \to (S)", size=44).move_to([3.8, 1.35, 0]), tex(r"S \to \lambda", size=44).move_to([3.8, 0.7, 0]))
        self.play(m.FadeIn(title), m.LaggedStart(*[m.FadeIn(rule) for rule in rules], lag_ratio=0.3), run_time=1.2)
        kinds = m.VGroup(words("$S$ es la variable inicial", size=28, color=AMBER).move_to([3.8, -0.15, 0]), words("los paréntesis son los terminales", size=28, color=BLUE).move_to([3.8, -0.65, 0]))
        self.play(m.FadeIn(kinds))
        box = None
        for k, (text, where, rule) in enumerate(STEPS):
            line = m.VGroup(*[tex(letter, size=44) for letter in text]).arrange(m.RIGHT, buff=0.13).move_to([-3.5, 2.05 - 0.6 * k, 0])
            for part, letter in zip(line, text):
                part.set_color(AMBER if letter == "S" else BLUE)
            arrow = tex(r"\Rightarrow", size=34, color=MUTED).move_to([-5.9, 2.05 - 0.6 * k, 0])
            self.play(m.FadeIn(line), *([m.FadeIn(arrow)] if k else []), run_time=0.6)
            if where is None:
                continue
            used = {0: 0, 1: 1, 2: 1, 3: 2, 4: 1, 5: 2}[k]
            x = line[where].get_center()[0]
            ring = m.Line([x - 0.16, 1.8 - 0.6 * k, 0], [x + 0.16, 1.8 - 0.6 * k, 0], color=GREEN, stroke_width=6)
            fresh = m.Rectangle(width=2.4, height=0.6, color=GREEN, stroke_width=3).move_to(rules[used].get_center())
            moves = [m.FadeIn(ring)]
            if box:
                moves.append(m.FadeOut(box, run_time=0.2))
            self.play(*moves, m.FadeIn(fresh), run_time=0.5)
            box = fresh
            self.wait(0.45)
        self.play(m.FadeOut(box), run_time=0.3)
        word, height = "(())()", 0
        spots = [[LEFT, GROUND, 0]]
        for k, letter in enumerate(word):
            height += 1 if letter == "(" else -1
            spots.append([LEFT + SIDE * (k + 1), GROUND + 0.42 * height, 0])
        base = m.Line([LEFT - 0.2, GROUND, 0], [LEFT + SIDE * 6 + 0.2, GROUND, 0], color=MUTED, stroke_width=2)
        ridge = m.VMobject(color=GREEN, stroke_width=6).set_points_as_corners(spots)
        self.play(m.FadeIn(base), m.Create(ridge), run_time=1.6)
        balance = words("sube con $($ y baja con $)$: termina en el suelo", size=28, color=GREEN).move_to([3.8, -1.6, 0])
        self.play(m.FadeIn(balance))
        never = words("$)($ no sale con ninguna derivación", size=28, color=RED).move_to([3.8, -2.3, 0])
        self.play(m.FadeIn(never))
        self.wait(1.2)
        end = words("Tres reglas generan todos los paréntesis balanceados", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
