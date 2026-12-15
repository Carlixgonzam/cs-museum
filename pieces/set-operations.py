import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, AMBER

WIDTH = 5.0
HEIGHT = 3.3


def venn(center):
    box = m.Rectangle(width=WIDTH, height=HEIGHT, stroke_color=DIM, stroke_width=2).move_to(center)
    a = m.Circle(radius=1.05, stroke_color=INK, stroke_width=2).move_to(center + m.LEFT * 0.6)
    b = m.Circle(radius=1.05, stroke_color=INK, stroke_width=2).move_to(center + m.RIGHT * 0.6)
    names = m.VGroup(
        tex("A", size=34).move_to(a.get_center() + m.LEFT * 1.45 + m.UP * 0.9),
        tex("B", size=34).move_to(b.get_center() + m.RIGHT * 1.45 + m.UP * 0.9),
    )
    return box, a, b, names


def region(shape, color, opacity):
    return shape.set_fill(color, opacity=opacity).set_stroke(width=0).set_z_index(-1)


class Room(Piece):
    def construct(self):
        title = words("Leyes de De Morgan", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        left_center = m.LEFT * 3.3 + m.UP * 0.3
        right_center = m.RIGHT * 3.3 + m.UP * 0.3
        lbox, la, lb, lnames = venn(left_center)
        rbox, ra, rb, rnames = venn(right_center)
        self.play(m.FadeIn(title))
        self.play(m.Create(lbox), m.Create(la), m.Create(lb), m.FadeIn(lnames), m.Create(rbox), m.Create(ra), m.Create(rb), m.FadeIn(rnames))

        left_label = tex(r"(A \cup B)^c", size=42).next_to(lbox, m.DOWN, buff=0.4)
        self.play(m.Write(left_label))
        union = region(m.Union(la.copy(), lb.copy()), BLUE, 0.45)
        self.play(m.FadeIn(union))
        self.wait(0.8)
        outside = region(m.Difference(lbox.copy(), m.Union(la.copy(), lb.copy())), AMBER, 0.5)
        self.play(m.FadeOut(union), m.FadeIn(outside))
        self.wait(2)

        right_label = tex(r"A^c \cap B^c", size=42).next_to(rbox, m.DOWN, buff=0.4)
        self.play(m.Write(right_label))
        not_a = region(m.Difference(rbox.copy(), ra.copy()), BLUE, 0.3)
        self.play(m.FadeIn(not_a))
        self.wait(0.6)
        not_b = region(m.Difference(rbox.copy(), rb.copy()), TEAL, 0.3)
        self.play(m.FadeIn(not_b))
        self.wait(0.8)
        both = region(m.Difference(rbox.copy(), m.Union(ra.copy(), rb.copy())), AMBER, 0.5)
        self.play(m.FadeOut(not_a), m.FadeOut(not_b), m.FadeIn(both))
        self.wait(2)

        law = tex(r"(A \cup B)^c = A^c \cap B^c", size=50, color=AMBER).to_edge(m.DOWN, buff=0.5)
        answer = words("La misma región, pintada de dos maneras", size=34).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, answer), m.Write(law))
        self.wait(3)
