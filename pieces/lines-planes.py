import manimgx as m
from style import Piece, Space, grow, tex, words, MUTED, BLUE, TEAL, AMBER

R = 1.9


class Room(Piece):
    def construct(self):
        space = Space(center=(-3.7, -0.5), unit=1.15, turn=50)
        title = words("Un plano queda fijo con un punto y una normal", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        floor = space.patch([(-R, -R, 0), (R, -R, 0), (R, R, 0), (-R, R, 0)], BLUE, 0.3, layer=1)
        first = tex("z = 0", size=46, color=BLUE).move_to([3.0, 2.0, 0])
        first_normal = tex("n_1 = (0, 0, 1)", size=36, color=BLUE).move_to([5.2, 2.0, 0])
        n1 = space.arrow((0, 0, 1), BLUE, layer=4)
        spokes = [(1.2, 0, 0), (0, 1.2, 0), (-1.2, 0, 0), (0, -1.2, 0), (0.85, 0.85, 0), (-0.85, -0.85, 0)]
        rays = m.VGroup(*[space.arrow(p, MUTED, width=3, layer=2) for p in spokes])
        self.play(m.FadeIn(title))
        grow(self, n1)
        self.add(rays)
        self.play(*[r.grown.animate.set_value(1) for r in rays], run_time=1)
        self.play(m.FadeIn(floor), m.FadeIn(first), m.FadeIn(first_normal))
        every = words("todo lo perpendicular a $n_1$", size=30, color=MUTED).move_to([3.9, 1.35, 0])
        self.play(m.FadeIn(every))
        self.wait(1.4)

        self.play(*[r.grown.animate.set_value(0) for r in rays], m.FadeOut(every), run_time=0.8)
        self.remove(rays)
        low = space.patch([(1, -R, 0), (1, R, 0), (2.1, R, -1.1), (2.1, -R, -1.1)], TEAL, 0.3, layer=0)
        high = space.patch([(1, -R, 0), (1, R, 0), (-0.9, R, 1.9), (-0.9, -R, 1.9)], TEAL, 0.3, layer=2)
        n2 = space.arrow((1.5, 0.9, 1.5), TEAL, start=(0.5, 0.9, 0.5), layer=4)
        second = tex("x + z = 1", size=46, color=TEAL).move_to([3.0, 1.0, 0])
        second_normal = tex("n_2 = (1, 0, 1)", size=36, color=TEAL).move_to([5.4, 1.0, 0])
        self.play(m.FadeIn(low), m.FadeIn(high), m.FadeIn(second), run_time=1.3)
        self.add(n2)
        self.play(n2.grown.animate.set_value(1), m.FadeIn(second_normal))
        self.play(space.turn.animate.set_value(15), run_time=3)
        self.wait(0.4)

        shared = space.line((1, -2.3, 0), (1, 2.3, 0), AMBER, 8, layer=3)
        point = space.dot((1, 0, 0), AMBER, 0.11, layer=5)
        cut = tex("(x, y, z) = (1, 0, 0) + t\\,(0, 1, 0)", size=42, color=AMBER).move_to([3.9, -0.5, 0])
        self.play(m.FadeIn(shared), m.FadeIn(point))
        self.play(m.FadeIn(cut))
        way = tex(r"n_1 \times n_2 = (0, 1, 0)", size=42).move_to([3.9, -1.5, 0])
        why = words("perpendicular a las dos normales", size=28, color=MUTED).next_to(way, m.DOWN, buff=0.25)
        self.play(m.FadeIn(way), m.FadeIn(why))
        self.play(space.turn.animate.set_value(60), run_time=3.4)
        end = words("Dos planos que no son paralelos se cortan en una recta", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
