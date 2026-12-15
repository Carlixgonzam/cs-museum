import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, AMBER, RED, GREEN

PRIMES = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]


def as_two_squares(p):
    for a in range(1, p):
        for b in range(a, p):
            if a * a + b * b == p:
                return a, b
    return None


class Room(Piece):
    def construct(self):
        title = words("¿Qué primos impares son suma de dos cuadrados?", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        self.play(m.FadeIn(title))
        cells = m.VGroup()
        for i, p in enumerate(PRIMES):
            pair = as_two_squares(p)
            if pair:
                text = rf"{p} = {pair[0]}^2 + {pair[1]}^2"
                color = GREEN
            else:
                text = rf"{p}"
                color = RED
            cells.add(tex(text, size=32, color=color))
        cells.arrange_in_grid(rows=4, cols=3, buff=(0.9, 0.4), flow_order="dr", col_alignments="lll").move_to([-2.4, -0.1, 0])
        self.play(m.LaggedStart(*[m.FadeIn(c) for c in cells], lag_ratio=0.12), run_time=3)
        self.wait(1)

        rule_one = words("los verdes: $p \\equiv 1 \\pmod 4$", size=32, color=GREEN).move_to([4.2, 0.8, 0])
        rule_three = words("los rojos: $p \\equiv 3 \\pmod 4$", size=32, color=RED).move_to([4.2, 0.0, 0])
        self.play(m.FadeIn(rule_one))
        self.wait(0.6)
        self.play(m.FadeIn(rule_three))
        self.wait(1.5)
        why = words("un cuadrado deja resto 0 o 1 al dividir por 4", size=30, color=MUTED).to_edge(m.DOWN, buff=0.7)
        self.play(m.FadeIn(why))
        self.wait(2.5)
        end = words("Fermat: $p$ impar es $a^2 + b^2$ si y solo si $p \\equiv 1 \\pmod 4$", size=34).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, end))
        self.wait(3)
