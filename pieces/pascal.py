from math import comb

import manimgx as m
import numpy as np

from style import AMBER, DIM, INK, MUTED, Piece, tex, words

SMALL_ROWS = 7
BIG_ROWS = 32


def small_spot(n, k):
    return np.array([-2.6 + (k - n / 2) * 0.95, 2.9 - n * 0.68, 0.0])


def big_spot(n, k):
    step = 0.215
    return np.array([2.2 + (k - n / 2) * step, 3.45 - n * step, 0.0])


class Pascal(Piece):
    def construct(self):
        numbers = {}
        first = tex("1", size=34).move_to(small_spot(0, 0))
        numbers[0, 0] = first
        self.play(m.FadeIn(first, scale=0.6))

        for n in range(1, SMALL_ROWS):
            slow = n <= 3
            edges = [tex("1", size=34).move_to(small_spot(n, k)) for k in (0, n)]
            numbers[n, 0], numbers[n, n] = edges
            self.play(*(m.FadeIn(e, shift=0.15 * m.DOWN) for e in edges), run_time=0.5 if slow else 0.3)
            merges = []
            for k in range(1, n):
                child = tex(str(comb(n, k)), size=34).move_to(small_spot(n, k))
                parents = m.VGroup(numbers[n - 1, k - 1].copy(), numbers[n - 1, k].copy())
                merges.append(m.ReplacementTransform(parents, child))
                numbers[n, k] = child
            if not merges:
                continue
            if slow:
                for merge in merges:
                    self.play(merge, run_time=0.8)
            else:
                self.play(*merges, run_time=0.9)

        rule = tex(r"\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}", size=40).move_to([3.6, 1.4, 0])
        self.play(m.Write(rule), run_time=1.6)
        self.wait(1.5)

        odd = [key for key in numbers if comb(*key) % 2]
        even = [key for key in numbers if not comb(*key) % 2]
        legend = words("los impares", size=34, color=AMBER).next_to(rule, m.DOWN, buff=0.6)
        self.play(*(numbers[key].animate.set_color(AMBER) for key in odd),
                  *(numbers[key].animate.set_color(DIM) for key in even),
                  m.FadeIn(legend, shift=0.1 * m.UP), run_time=1.2)
        self.wait(1.5)

        self.play(m.FadeOut(rule), m.FadeOut(legend), *(m.FadeOut(numbers[key]) for key in even), run_time=0.8)

        dots = {}
        for n in range(BIG_ROWS):
            for k in range(n + 1):
                if comb(n, k) % 2:
                    dots[n, k] = m.Square(side_length=0.17, stroke_width=0, fill_color=AMBER,
                                          fill_opacity=1).move_to(big_spot(n, k))
        self.play(*(m.ReplacementTransform(numbers[key], dots[key]) for key in odd), run_time=1.6)

        later = [m.VGroup(*(dots[n, k] for k in range(n + 1) if (n, k) in dots)) for n in range(SMALL_ROWS, BIG_ROWS)]
        self.play(m.LaggedStart(*(m.FadeIn(row) for row in later), lag_ratio=0.25), run_time=5.0)
        self.wait(1.0)

        caption = m.VGroup(
            words("Las primeras 32 filas", size=34),
            words("del triángulo de Pascal,", size=34),
            words("solo los números impares", size=34, color=AMBER),
        ).arrange(m.DOWN, aligned_edge=m.LEFT, buff=0.2).move_to([-4.3, -1.6, 0])
        self.play(m.FadeIn(caption, shift=0.1 * m.UP), run_time=1.2)
        self.wait(3.5)
