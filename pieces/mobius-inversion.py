import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, AMBER, RED, GREEN

DIVISORS = [1, 2, 3, 4, 6, 12]
PHI = {1: 1, 2: 1, 3: 2, 4: 2, 6: 2, 12: 4}


class Room(Piece):
    def construct(self):
        title = words("Sumar sobre divisores, y deshacer la suma", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        items = m.VGroup(*[tex(str(d), size=48) for d in DIVISORS]).arrange(m.RIGHT, buff=1.0).move_to(m.UP * 1.9)
        self.play(m.FadeIn(title))
        self.play(m.LaggedStart(*[m.FadeIn(i) for i in items], lag_ratio=0.1))
        phis = m.VGroup(*[tex(str(PHI[d]), size=40, color=BLUE).next_to(item, m.DOWN, buff=0.45) for d, item in zip(DIVISORS, items)])
        name = tex(r"\varphi(d)", size=36, color=BLUE).next_to(phis, m.LEFT, buff=0.8)
        self.play(m.FadeIn(name), m.LaggedStart(*[m.FadeIn(p, shift=m.DOWN * 0.2) for p in phis], lag_ratio=0.15))
        total = tex(r"1 + 1 + 2 + 2 + 2 + 4 = 12", size=40, color=BLUE).move_to(m.UP * 0.0)
        self.play(m.Write(total))
        self.wait(1.2)

        gauss = tex(r"F(n) = \sum_{d \mid n} f(d)", size=40).move_to([-3.4, -1.4, 0])
        arrow = m.Arrow([-0.9, -1.4, 0], [0.5, -1.4, 0], buff=0, color=AMBER)
        back = tex(r"f(n) = \sum_{d \mid n} \mu(d)\, F\!\left(\tfrac{n}{d}\right)", size=40, color=AMBER).move_to([3.4, -1.4, 0])
        self.play(m.Write(gauss))
        self.wait(0.8)
        self.play(m.GrowArrow(arrow), m.Write(back))
        self.wait(1.2)
        example = tex(r"\varphi(12) = 12 - 6 - 4 + 2 = 4", size=40, color=GREEN).move_to(m.DOWN * 2.8)
        self.play(m.Write(example), m.Indicate(phis[-1], color=GREEN))
        end = words("Inversión de Möbius", size=36).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, end))
        self.wait(3)
