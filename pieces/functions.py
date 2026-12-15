import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, AMBER, RED, GREEN

LEFT_X = -2.6
RIGHT_X = 2.6


def point(x, y, name):
    dot = m.Dot([x, y, 0], radius=0.09, color=INK)
    label = tex(name, size=32, color=MUTED).next_to(dot, m.LEFT if x < 0 else m.RIGHT, buff=0.25)
    return m.VGroup(dot, label)


def arrow(start, end, color=BLUE):
    return m.Arrow(start[0].get_center(), end[0].get_center(), buff=0.15, color=color, stroke_width=4, max_tip_length_to_length_ratio=0.08)


class Room(Piece):
    def construct(self):
        title = words("Una función: a cada elemento, exactamente una flecha", size=32, color=MUTED).to_edge(m.UP, buff=0.6)
        domain = [point(LEFT_X, y, n) for y, n in zip([1.0, 0.0, -1.0], ["a", "b", "c"])]
        targets = [point(RIGHT_X, y, n) for y, n in zip([1.5, 0.5, -0.5, -1.5], ["1", "2", "3", "4"])]
        left_oval = m.Ellipse(width=1.9, height=3.4, color=DIM).move_to([LEFT_X - 0.2, -0.0, 0])
        right_oval = m.Ellipse(width=1.9, height=4.2, color=DIM).move_to([RIGHT_X + 0.2, 0.0, 0])
        self.play(m.FadeIn(title))
        self.play(m.Create(left_oval), m.Create(right_oval), *[m.FadeIn(p) for p in domain + targets])

        arrows = [arrow(domain[0], targets[0]), arrow(domain[1], targets[0]), arrow(domain[2], targets[2])]
        self.play(*[m.GrowArrow(a) for a in arrows])
        self.wait(0.6)
        clash = m.Circle(radius=0.3, color=RED).move_to(targets[0][0])
        verdict = words("dos flechas llegan al 1: no es inyectiva", size=32, color=RED).to_edge(m.DOWN, buff=0.7)
        self.play(m.Create(clash), m.FadeIn(verdict))
        self.wait(1.5)

        fixed = arrow(domain[1], targets[1])
        self.play(m.Transform(arrows[1], fixed), m.FadeOut(clash))
        lonely = m.Circle(radius=0.3, color=RED).move_to(targets[3][0])
        verdict2 = words("inyectiva, pero al 4 no llega nada: no es sobreyectiva", size=32, color=AMBER).to_edge(m.DOWN, buff=0.7)
        self.play(m.Create(lonely), m.Transform(verdict, verdict2))
        self.wait(1.5)

        self.play(m.FadeOut(targets[3]), m.FadeOut(lonely), right_oval.animate.stretch_to_fit_height(3.4).move_to([RIGHT_X + 0.2, 0.5, 0]))
        verdict3 = words("biyectiva: cada elemento recibe exactamente una", size=32, color=GREEN).to_edge(m.DOWN, buff=0.7)
        self.play(m.Transform(verdict, verdict3), *[m.Indicate(t[0], color=GREEN) for t in targets[:3]])
        self.wait(1.2)

        back = [arrow(t, d, TEAL) for d, t in zip(domain, targets[:3])]
        self.play(*[m.FadeOut(a) for a in arrows])
        self.play(*[m.GrowArrow(a) for a in back])
        inverse = tex(r"f^{-1}", size=44, color=TEAL).move_to([0, 2.0, 0])
        verdict4 = words("y por eso se puede devolver", size=32, color=TEAL).to_edge(m.DOWN, buff=0.7)
        self.play(m.Write(inverse), m.Transform(verdict, verdict4))
        self.wait(3)
