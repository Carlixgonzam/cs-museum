import math
import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, AMBER, RED, GREEN

N = 12


def place(k):
    row, col = divmod(k - 1, 6)
    return [-4.5 + col * 1.1, 1.3 - row * 1.3, 0]


class Room(Piece):
    def construct(self):
        title = words("¿Cuántos números del 1 al 12 no comparten factores con 12?", size=32, color=MUTED).to_edge(m.UP, buff=0.6)
        numbers = {k: tex(str(k), size=46).move_to(place(k)) for k in range(1, N + 1)}
        self.play(m.FadeIn(title))
        self.play(m.LaggedStart(*[m.FadeIn(t) for t in numbers.values()], lag_ratio=0.06))
        self.wait(0.6)

        factor = tex(r"12 = 2^2 \cdot 3", size=42, color=MUTED).move_to([3.6, 1.3, 0])
        self.play(m.Write(factor))
        for p, color in [(2, BLUE), (3, TEAL)]:
            hit = [k for k in range(p, N + 1, p)]
            label = tex(rf"\text{{múltiplos de }} {p}", size=34, color=color).move_to([3.6, 0.4 if p == 2 else -0.3, 0])
            shift = -0.2 if p == 2 else 0.2
            crosses = m.VGroup(*[
                m.Dot([place(k)[0] + shift, place(k)[1] - 0.45, 0], radius=0.09, color=color) for k in hit
            ])
            self.play(m.FadeIn(label), m.LaggedStart(*[m.Create(c) for c in crosses], lag_ratio=0.1), *[numbers[k].animate.set_color(DIM) for k in hit], run_time=1.6)
            self.wait(1)

        left = [k for k in range(1, N + 1) if math.gcd(k, N) == 1]
        rings = m.VGroup(*[m.Circle(radius=0.42, color=AMBER).move_to(place(k)) for k in left])
        self.play(*[numbers[k].animate.set_color(AMBER) for k in left], m.Create(rings))
        count = tex(r"\varphi(12) = 4", size=56, color=AMBER).move_to([3.6, -1.4, 0])
        self.play(m.Write(count))
        self.wait(2)

        product = tex(r"\varphi(12) = \varphi(4)\,\varphi(3) = 2 \cdot 2", size=44).to_edge(m.DOWN, buff=0.6)
        self.play(m.Write(product))
        end = words("Se quitan los múltiplos de cada primo de 12", size=34).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, end))
        self.wait(3)
