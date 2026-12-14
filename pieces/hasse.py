import manimgx as m
import numpy as np

from style import AMBER, BG, BLUE, DIM, INK, MUTED, Piece, tex, words

LEVELS = [[1], [2, 3, 5], [4, 6, 10, 15], [12, 20, 30], [60]]
PRIMES = {2, 3, 5}


def place(level, i, size):
    return np.array([-3.0 + (i - (size - 1) / 2) * 1.9, -3.0 + 1.45 * level, 0.0])


class Hasse(Piece):
    def construct(self):
        nodes, spots = {}, {}
        for level, row in enumerate(LEVELS):
            for i, d in enumerate(row):
                spots[d] = place(level, i, len(row))
                ring = m.Circle(radius=0.34, stroke_color=INK, stroke_width=3, fill_color=BG, fill_opacity=1)
                label = tex(str(d), size=30)
                nodes[d] = m.VGroup(ring, label).move_to(spots[d]).set_z_index(2)

        title = tex(r"D_{60} = \{\, d \in \mathbb{N} : d \mid 60 \,\}", size=40).move_to([3.9, 3.0, 0])
        self.play(m.Write(title), run_time=1.4)
        self.play(m.LaggedStart(*(m.GrowFromCenter(nodes[d]) for row in LEVELS for d in row), lag_ratio=0.1),
                  run_time=2.2)
        self.wait(0.6)

        order = tex(r"a \preceq b \iff a \mid b", size=40).next_to(title, m.DOWN, buff=0.5)
        divisors = sorted(nodes)
        pairs = [(a, b) for a in divisors for b in divisors if a < b and b % a == 0]
        lines = {
            pair: m.Line(spots[pair[0]], spots[pair[1]], stroke_color=DIM, stroke_width=1.6)
            for pair in pairs
        }
        self.play(m.Write(order), run_time=1.0)
        self.play(m.LaggedStart(*(m.Create(line) for line in lines.values()), lag_ratio=0.04), run_time=3.0)
        count = words(f"{len(pairs)} parejas comparables", size=30, color=MUTED).next_to(order, m.DOWN, buff=0.4)
        self.play(m.FadeIn(count, shift=0.1 * m.UP))
        self.wait(1.4)

        covers = [pair for pair in pairs if pair[1] // pair[0] in PRIMES]
        implied = [pair for pair in pairs if pair not in covers]
        erase = words("se borra lo que ya se deduce", size=30, color=MUTED).move_to(count)
        self.play(*(m.FadeOut(lines[pair]) for pair in implied), m.FadeTransform(count, erase), run_time=1.6)
        self.play(*(lines[pair].animate.set_stroke(INK, width=3) for pair in covers), run_time=0.8)
        self.wait(1.4)

        chain = [1, 2, 4, 12, 60]
        chain_note = words("una cadena: todos se comparan", size=30, color=AMBER).next_to(erase, m.DOWN, buff=0.7)
        self.play(*(nodes[d][0].animate.set_stroke(AMBER, width=5) for d in chain),
                  *(lines[a, b].animate.set_stroke(AMBER, width=5) for a, b in zip(chain, chain[1:])),
                  m.FadeIn(chain_note, shift=0.1 * m.UP), run_time=1.4)
        self.wait(1.6)

        loose = [4, 6, 10, 15]
        loose_note = words("4, 6, 10 y 15 no se comparan entre sí", size=30, color=BLUE)
        loose_note.next_to(chain_note, m.DOWN, buff=0.35)
        self.play(*(nodes[d][1].animate.set_color(BLUE) for d in loose), m.FadeIn(loose_note, shift=0.1 * m.UP),
                  run_time=1.2)
        self.wait(1.6)

        verdict = m.VGroup(words("un orden parcial:", size=32),
                           words("reflexivo, antisimétrico y transitivo", size=30, color=MUTED))
        verdict.arrange(m.DOWN, buff=0.2).next_to(loose_note, m.DOWN, buff=0.8)
        self.play(m.Write(verdict), run_time=1.6)
        self.wait(3)
