import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, AMBER, GREEN

CASES = [(2, 3), (5, 7), (10, 11), (20, 23), (40, 41)]


def is_prime(n):
    return n > 1 and all(n % k for k in range(2, int(n ** 0.5) + 1))


class Room(Piece):
    def construct(self):
        title = words("Entre $n$ y $2n$ siempre hay un primo", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        self.play(m.FadeIn(title))
        rows = m.VGroup()
        for i, (n, p) in enumerate(CASES):
            y = 2.0 - 0.95 * i
            start = -4.6
            scale = 9.0 / (2 * CASES[-1][0])
            bar = m.Line([start + n * scale, y, 0], [start + 2 * n * scale, y, 0], color=DIM, stroke_width=6)
            left = tex(str(n), size=30, color=MUTED).next_to(bar, m.LEFT, buff=0.2)
            right = tex(str(2 * n), size=30, color=MUTED).next_to(bar, m.RIGHT, buff=0.2)
            primes = m.VGroup(*[
                m.Dot([start + k * scale, y, 0], radius=0.06, color=BLUE)
                for k in range(n + 1, 2 * n) if is_prime(k)
            ])
            row = m.VGroup(bar, left, right, primes)
            rows.add(row)
            self.play(m.Create(bar), m.FadeIn(left), m.FadeIn(right), run_time=0.6)
            self.play(m.LaggedStart(*[m.FadeIn(d, scale=0.4) for d in primes], lag_ratio=0.1), run_time=0.8)
        self.wait(1)
        many = words("y cada vez hay más", size=32, color=BLUE).move_to([0, -2.6, 0])
        self.play(m.FadeIn(many))
        self.wait(1.5)
        self.play(m.FadeOut(many))
        bound = tex(r"\binom{2n}{n} \text{ es divisible por todo primo } n < p \le 2n", size=36, color=AMBER).to_edge(m.DOWN, buff=0.35)
        self.play(m.Write(bound))
        end = words("Postulado de Bertrand, probado por Chebyshev", size=34).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, end))
        self.wait(3)
