import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, AMBER, GREEN

SPOTS = [(-4.5, 0.2), (-2.3, 0.2), (-0.1, 0.2), (2.1, 0.2), (4.3, 0.2)]


def where(i):
    return [SPOTS[i][0], SPOTS[i][1], 0]


def hop(a, b, color, height):
    return m.CurvedArrow(where(a), where(b), angle=-height, color=color, stroke_width=3, tip_length=0.2)


class Room(Piece):
    def construct(self):
        title = words("Una relación que no es transitiva", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        dots = m.VGroup(*[m.Dot(where(i), radius=0.13, color=INK) for i in range(len(SPOTS))])
        names = m.VGroup(*[tex(name, size=34, color=MUTED).next_to(dots[i], m.DOWN, buff=0.3) for i, name in enumerate("abcde")])
        self.play(m.FadeIn(title))
        self.play(m.FadeIn(dots), m.FadeIn(names))
        steps = m.VGroup(*[m.Arrow(where(i), where(i + 1), buff=0.2, color=BLUE, stroke_width=4) for i in range(4)])
        self.play(m.LaggedStart(*[m.GrowArrow(s) for s in steps], lag_ratio=0.3))
        self.wait(1)

        second = words("Se agregan solo las flechas que faltan", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, second))
        rounds = [
            [(0, 2), (1, 3), (2, 4)],
            [(0, 3), (1, 4)],
            [(0, 4)],
        ]
        added = m.VGroup()
        for gap, round_ in enumerate(rounds, start=2):
            group = m.VGroup(*[hop(a, b, AMBER, 0.6 + 0.25 * gap) for a, b in round_])
            added.add(group)
            self.play(*[m.Create(a) for a in group], run_time=1.2)
            self.wait(0.6)
        self.wait(0.8)
        self.play(added.animate.set_color(GREEN), steps.animate.set_color(GREEN))
        result = words("La clausura transitiva: la relación más pequeña que contiene a la original", size=32, color=GREEN).to_edge(m.DOWN, buff=0.6)
        self.play(m.FadeIn(result))
        formula = tex(r"R^{+} = R \cup R^2 \cup R^3 \cup \cdots", size=42).next_to(result, m.UP, buff=0.4)
        self.play(m.Write(formula))
        self.wait(3)
