import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

LEFT, LOW, WIDE, TALL = -6.5, -2.6, 0.345, 4.4


def bar(n, height, color, opacity):
    x = LEFT + WIDE * (n - 1)
    return m.Polygon([x, LOW, 0], [x + WIDE, LOW, 0], [x + WIDE, LOW + TALL * height, 0], [x, LOW + TALL * height, 0], color=color, fill_color=color,
                     fill_opacity=opacity, stroke_width=1.5)


def floor_of(n):
    return 1 / 2 ** math.ceil(math.log2(n))


class Room(Piece):
    def construct(self):
        title = words("Sumar medios sin parar", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        base = m.Line([LEFT, LOW, 0], [LEFT + 16.3 * WIDE, LOW, 0], color=MUTED, stroke_width=2)
        rule = tex(r"1 + \frac{1}{2} + \frac{1}{3} + \frac{1}{4} + \frac{1}{5} + \cdots", size=44, color=BLUE).move_to([3.8, 2.0, 0])
        tall = [bar(n, 1 / n, BLUE, 0.3) for n in range(1, 17)]
        self.play(m.FadeIn(title), m.FadeIn(base), m.FadeIn(rule))
        self.play(m.LaggedStart(*[m.FadeIn(part) for part in tall], lag_ratio=0.15), run_time=1.8)
        cut = words("cada barra se recorta a una más baja", size=28, color=AMBER).move_to([3.8, 1.15, 0])
        self.play(m.FadeIn(cut))
        groups = ((1, 1), (2, 2), (3, 4), (5, 8), (9, 16))
        tags = []
        for low, high in groups:
            short = [bar(n, floor_of(n), AMBER, 0.75) for n in range(low, high + 1)]
            middle = LEFT + WIDE * (low + high - 1) / 2
            size = r"1" if low == 1 else r"\tfrac{1}{2}"
            tag = tex(size, size=38, color=AMBER).move_to([middle, LOW + TALL / low + 0.35, 0])
            tags.append(tag)
            self.play(*[m.FadeIn(part) for part in short], m.FadeIn(tag), run_time=0.8)
        pack = tex(r"1 + \frac{1}{2} + \left(\frac{1}{4} + \frac{1}{4}\right) + \left(\frac{1}{8} + \cdots + \frac{1}{8}\right) + \cdots", size=33, color=AMBER).move_to([3.8, 0.35, 0])
        self.play(m.FadeIn(pack))
        less = words("hay infinitos grupos, y cada uno suma un medio", size=27, color=MUTED).move_to([3.8, -0.4, 0])
        self.play(m.FadeIn(less))
        self.wait(0.6)
        grows = tex(r"\sum \frac{1}{n} = \infty", size=46, color=RED).move_to([3.8, -1.25, 0])
        self.play(m.FadeIn(grows))
        self.wait(0.8)
        laws = m.VGroup(words("menor que una convergente: converge", size=30, color=GREEN), words("mayor que una divergente: diverge", size=30, color=RED)
                        ).arrange(m.DOWN, buff=0.22).move_to([3.8, -2.6, 0])
        self.play(m.FadeIn(laws[0]))
        self.play(m.FadeIn(laws[1]))
        self.wait(1)
        end = words("Con términos positivos, basta comparar con una serie conocida", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
