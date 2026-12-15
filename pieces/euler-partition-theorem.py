import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, AMBER, GREEN

ODD = ["7", "5+1+1", "3+3+1", "3+1+1+1+1", "1+1+1+1+1+1+1"]
DISTINCT = ["7", "5+2", "6+1", "4+3", "4+2+1"]


class Room(Piece):
    def construct(self):
        title = words("Particiones de 7", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        self.play(m.FadeIn(title))
        left_head = words("con partes impares", size=32, color=BLUE).move_to([-3.4, 2.2, 0])
        right_head = words("con partes distintas", size=32, color=TEAL).move_to([3.4, 2.2, 0])
        left = m.VGroup(*[tex(p, size=36) for p in ODD]).arrange(m.DOWN, buff=0.35).next_to(left_head, m.DOWN, buff=0.5)
        right = m.VGroup(*[tex(p, size=36) for p in DISTINCT]).arrange(m.DOWN, buff=0.35).next_to(right_head, m.DOWN, buff=0.5)
        self.play(m.FadeIn(left_head))
        self.play(m.LaggedStart(*[m.FadeIn(x) for x in left], lag_ratio=0.2))
        self.play(m.FadeIn(right_head))
        self.play(m.LaggedStart(*[m.FadeIn(x) for x in right], lag_ratio=0.2))
        self.wait(1)
        links = m.VGroup(*[
            m.Line(a.get_right(), b.get_left(), buff=0.3, color=AMBER, stroke_width=2)
            for a, b in zip(left, right)
        ])
        self.play(m.LaggedStart(*[m.Create(l) for l in links], lag_ratio=0.2), run_time=1.6)
        same = words("cinco y cinco", size=32, color=AMBER).move_to(m.DOWN * 2.6)
        self.play(m.FadeIn(same))
        self.wait(1.2)
        example = tex(r"3+3+1 \;\to\; 6+1", size=40, color=AMBER).move_to(m.DOWN * 2.6)
        hint = words("se juntan las partes iguales de a dos", size=28, color=MUTED).move_to(m.DOWN * 3.3)
        self.play(m.Transform(same, example), m.FadeIn(hint))
        self.wait(1.5)
        end = words("Euler: siempre hay tantas de un tipo como del otro", size=34).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, end))
        self.wait(3)
