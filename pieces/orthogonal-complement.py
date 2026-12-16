import math
import manimgx as m
from style import Piece, Space, grow, tex, words, MUTED, BLUE, TEAL, AMBER, GREEN

A = (1, 0, 0)
B = (0, 2, 1)
N = (0, -1, 2)
PART = (1, 2, 1)
WHOLE = (1, 1, 3)


def inside(s, t):
    return tuple(s * a + t * b for a, b in zip(A, B))


class Room(Piece):
    def construct(self):
        space = Space(center=(-3.7, -1.1), unit=0.92, turn=-35)
        title = words("Todo lo que es perpendicular a un plano", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        sheet = space.patch([inside(-2, -1), inside(2, -1), inside(2, 1), inside(-2, 1)], BLUE, 0.3, layer=1)
        name = tex("U", size=44, color=BLUE).set_z_index(6)
        name.add_updater(lambda t: t.move_to(space.outside(inside(-2, -1), 0.3)))
        plane = tex("U:\; -y + 2z = 0", size=42, color=BLUE).move_to([3.8, 2.0, 0])
        self.play(m.FadeIn(title))
        self.play(m.FadeIn(sheet), m.FadeIn(name), m.FadeIn(plane))
        turns = [k * math.pi / 4 for k in range(8)]
        rays = m.VGroup(*[space.arrow(inside(1.5 * math.cos(t), 0.75 * math.sin(t)), MUTED, width=3, layer=2) for t in turns])
        self.add(rays)
        self.play(*[r.grown.animate.set_value(1) for r in rays], run_time=1)

        up = space.line((0, 0, 0), tuple(1.5 * c for c in N), TEAL, 4, layer=2)
        down = space.line((0, 0, 0), tuple(-0.8 * c for c in N), TEAL, 4, layer=0)
        n = space.arrow(N, TEAL, width=8, layer=4)
        line = tex("U^\\perp:\; t\\,(0, -1, 2)", size=42, color=TEAL).move_to([3.8, 1.1, 0])
        grow(self, n)
        self.play(m.FadeIn(up), m.FadeIn(down), m.FadeIn(line))
        corner = space.square_corner(B, N)
        self.play(m.FadeIn(corner))
        self.play(space.turn.animate.set_value(20), run_time=3)
        dims = tex("2", "+", "1", "= 3", size=54).move_to([3.8, 0.0, 0])
        dims[0].set_color(BLUE)
        dims[2].set_color(TEAL)
        self.play(m.FadeIn(dims))
        self.wait(1.2)

        self.play(*[r.grown.animate.set_value(0) for r in rays], run_time=0.7)
        self.remove(rays)
        v = space.arrow(WHOLE, AMBER, width=8, layer=5)
        u = space.arrow(PART, BLUE, width=8, layer=4)
        rest = space.arrow(WHOLE, TEAL, start=PART, width=5, layer=4)
        grow(self, v)
        grow(self, u)
        grow(self, rest)
        split = tex("(1, 1, 3)", "=", "(1, 2, 1)", "+", "(0, -1, 2)", size=42).move_to([3.8, -1.4, 0])
        split[0].set_color(AMBER)
        split[2].set_color(BLUE)
        split[4].set_color(TEAL)
        note = words("una parte en $U$ y otra en $U^\\perp$", size=30, color=MUTED).next_to(split, m.DOWN, buff=0.28)
        self.play(m.FadeIn(split), m.FadeIn(note))
        self.play(space.turn.animate.set_value(-15), run_time=3)
        end = words("Cada vector se parte en dos de una sola manera", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
