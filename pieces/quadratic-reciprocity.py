import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, AMBER, RED, GREEN

P = 13
A = 5
HALF = (P - 1) // 2


class Room(Piece):
    def construct(self):
        title = words("Lema de Gauss: multiplicar $1, \\dots, 6$ por 5, módulo 13", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        self.play(m.FadeIn(title))
        tops = m.VGroup(*[tex(str(k), size=44) for k in range(1, HALF + 1)]).arrange(m.RIGHT, buff=1.0).move_to(m.UP * 1.7)
        self.play(m.FadeIn(tops))
        bottoms = m.VGroup()
        for k, top in zip(range(1, HALF + 1), tops):
            r = A * k % P
            color = RED if r > HALF else BLUE
            item = tex(str(r), size=44, color=color).move_to(top.get_center() + m.DOWN * 1.3)
            bottoms.add(item)
        self.play(*[m.TransformFromCopy(t, b) for t, b in zip(tops, bottoms)], run_time=1.6)
        count = words("en rojo, los 3 que pasan de $13/2$", size=32, color=RED).move_to(m.DOWN * 0.6)
        self.play(m.FadeIn(count))
        result = tex(r"\left(\frac{5}{13}\right) = (-1)^3 = -1", size=44, color=AMBER).move_to(m.DOWN * 1.7)
        self.play(m.Write(result))
        self.wait(1.5)

        law = tex(r"\left(\frac{p}{q}\right)\left(\frac{q}{p}\right) = (-1)^{\frac{p-1}{2}\cdot\frac{q-1}{2}}", size=44).to_edge(m.DOWN, buff=0.4)
        self.play(m.FadeOut(count), result.animate.move_to(m.DOWN * 0.8))
        self.play(m.Write(law))
        end = words("Con este lema se prueba la reciprocidad cuadrática", size=34).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, end))
        self.wait(4)
