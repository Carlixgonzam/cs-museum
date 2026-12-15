import manimgx as m
from style import Piece, tex, words, INK, MUTED, BLUE, AMBER, RED, GREEN

PRIMES = [2, 3, 5, 7]


class Room(Piece):
    def construct(self):
        title = words("Supongamos que estos son todos los primos", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        primes = m.VGroup(*[tex(str(p), size=56, color=BLUE) for p in PRIMES]).arrange(m.RIGHT, buff=0.9).move_to(m.UP * 1.9)
        self.play(m.FadeIn(title))
        self.play(m.LaggedStart(*[m.FadeIn(p, shift=m.DOWN * 0.2) for p in primes], lag_ratio=0.2))
        self.wait(1)

        number = tex(r"N = 2 \cdot 3 \cdot 5 \cdot 7 + 1 = 211", size=46).move_to(m.UP * 0.8)
        self.play(m.Write(number))
        self.wait(1)

        rows = m.VGroup(*[
            tex(rf"211 = {p} \cdot {211 // p}", "+", "1", size=40) for p in PRIMES
        ]).arrange_in_grid(rows=2, cols=2, buff=(1.4, 0.45)).move_to(m.DOWN * 0.7)
        for row in rows:
            row[2].set_color(AMBER)
            self.play(m.Write(row), run_time=0.8)
        self.wait(0.8)
        rest = words("ninguno de la lista divide a 211", size=34, color=AMBER).move_to(m.DOWN * 2.1)
        self.play(m.FadeIn(rest))
        self.wait(1.5)

        clash = words("pero 211 tiene algún factor primo: falta en la lista", size=34, color=RED).move_to(m.DOWN * 2.1)
        self.play(m.Transform(rest, clash))
        self.play(m.Indicate(primes, color=RED))
        self.wait(1.5)

        end = words("Contradicción: hay infinitos primos", size=38, color=GREEN).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, end))
        self.wait(3)
