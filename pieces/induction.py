import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, AMBER, GREEN

COUNT = 9


class Room(Piece):
    def construct(self):
        title = words("Si cae el primero y cada uno tumba al siguiente…", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        floor = m.Line([-6, -0.6, 0], [6, -0.6, 0], color=DIM)
        tiles = m.VGroup(*[
            m.Rectangle(width=0.28, height=1.6, stroke_width=0, fill_color=BLUE, fill_opacity=0.9)
            .move_to([-5.2 + 1.15 * i, 0.2, 0])
            for i in range(COUNT)
        ])
        names = m.VGroup(*[tex(f"P({i + 1})", size=28, color=MUTED).next_to(tiles[i], m.DOWN, buff=0.45) for i in range(COUNT)])
        self.play(m.FadeIn(title))
        self.play(m.Create(floor), m.FadeIn(tiles), m.FadeIn(names))
        self.wait(0.8)

        base = words("caso base: $P(1)$", size=32, color=AMBER).move_to(m.DOWN * 2.2)
        self.play(m.FadeIn(base), tiles[0].animate.set_fill(AMBER))
        self.wait(0.6)
        step = words("paso: $P(k) \\Rightarrow P(k+1)$", size=32, color=TEAL).move_to(m.DOWN * 2.2)
        self.play(m.Transform(base, step))
        for i in range(COUNT):
            corner = tiles[i].get_corner(m.DR)
            self.play(m.Rotate(tiles[i], angle=-1.05, about_point=corner), tiles[i].animate.set_fill(GREEN), run_time=0.45)
        self.wait(0.8)
        all_true = words("…caen todos: $P(n)$ vale para todo $n$", size=34, color=GREEN).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, all_true))
        self.wait(1.5)

        self.play(m.FadeOut(tiles), m.FadeOut(names), m.FadeOut(floor), m.FadeOut(base))
        formula = tex(r"1 + 2 + \cdots + n = \frac{n(n+1)}{2}", size=46).move_to(m.UP * 1.6)
        self.play(m.Write(formula))
        stairs = m.VGroup()
        for col in range(5):
            for row in range(col + 1):
                stairs.add(m.Square(0.42, stroke_color=INK, stroke_width=1.5, fill_color=BLUE, fill_opacity=0.7).move_to([-1.0 + col * 0.42, -1.9 + row * 0.42, 0]))
        self.play(m.LaggedStart(*[m.FadeIn(s) for s in stairs[:10]], lag_ratio=0.05))
        newest = stairs[10:]
        self.play(m.FadeIn(newest), *[s.animate.set_fill(AMBER) for s in newest])
        caption = tex(r"\frac{4 \cdot 5}{2} + 5 = \frac{5 \cdot 6}{2}", size=38, color=AMBER).move_to([3.4, -1.1, 0])
        self.play(m.Write(caption))
        self.wait(3)
