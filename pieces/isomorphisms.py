import math
import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, AMBER, GREEN

DIVISORS = {1: (0, -1.5), 2: (-1.1, 0), 3: (1.1, 0), 6: (0, 1.5)}
SUBSETS = {r"\varnothing": (0, -1.5), r"\{a\}": (-1.1, 0), r"\{b\}": (1.1, 0), r"\{a,b\}": (0, 1.5)}
ORDER_A = [1, 2, 3, 6]
ORDER_B = list(SUBSETS)
COLORS = [BLUE, TEAL, AMBER, GREEN]


def diagram(spots, x, labels):
    items = {}
    for key, (dx, dy) in spots.items():
        items[key] = tex(labels(key), size=40).move_to([x + dx, dy - 0.3, 0])
    keys = list(spots)
    lines = m.VGroup(
        m.Line(items[keys[0]].get_top(), items[keys[1]].get_bottom(), buff=0.12, color=DIM),
        m.Line(items[keys[0]].get_top(), items[keys[2]].get_bottom(), buff=0.12, color=DIM),
        m.Line(items[keys[1]].get_top(), items[keys[3]].get_bottom(), buff=0.12, color=DIM),
        m.Line(items[keys[2]].get_top(), items[keys[3]].get_bottom(), buff=0.12, color=DIM),
    )
    return items, lines


class Room(Piece):
    def construct(self):
        title = words("Dos órdenes que parecen distintos", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        left, left_lines = diagram(DIVISORS, -3.6, str)
        right, right_lines = diagram(SUBSETS, 3.6, lambda k: k)
        left_name = words("divisores de 6", size=30, color=MUTED).move_to([-3.6, -2.7, 0])
        right_name = words("subconjuntos de $\\{a,b\\}$", size=30, color=MUTED).move_to([3.6, -2.7, 0])
        self.play(m.FadeIn(title))
        self.play(*[m.FadeIn(v) for v in left.values()], m.Create(left_lines), m.FadeIn(left_name))
        self.play(*[m.FadeIn(v) for v in right.values()], m.Create(right_lines), m.FadeIn(right_name))
        self.wait(1.2)

        second = words("La misma forma: se pueden emparejar", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, second))
        for a, b, color in zip(ORDER_A, ORDER_B, COLORS):
            self.play(left[a].animate.set_color(color), right[b].animate.set_color(color), run_time=0.6)
        rule = tex(r"2 \mapsto \{a\}, \quad 3 \mapsto \{b\}", size=40).move_to([0, 2.2, 0])
        self.play(m.Write(rule))
        self.wait(1)

        self.play(left_lines.animate.set_color(AMBER), right_lines.animate.set_color(AMBER), run_time=1.2)
        self.wait(1)
        end = words("Isomorfismo: biyección que respeta el orden", size=34).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, end))
        formula = tex(r"a \mid b \iff f(a) \subseteq f(b)", size=40, color=AMBER).move_to([0, -3.3, 0])
        self.play(m.Write(formula))
        self.wait(3)
