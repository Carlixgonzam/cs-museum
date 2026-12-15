import manimgx as m
from style import Piece, tex, words, INK, MUTED, BLUE, TEAL, AMBER


class Room(Piece):
    def construct(self):
        title = words("Para probar que algo implica otra cosa", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        self.play(m.FadeIn(title))

        claim = tex(r"n^2 \text{ par}", r"\;\Longrightarrow\;", r"n \text{ par}", size=50).move_to(m.UP * 1.7)
        claim[0].set_color(BLUE)
        claim[2].set_color(TEAL)
        self.play(m.Write(claim))
        self.wait(1.5)

        flipped = tex(r"n \text{ impar}", r"\;\Longrightarrow\;", r"n^2 \text{ impar}", size=50).move_to(m.UP * 1.7)
        flipped[0].set_color(TEAL)
        flipped[2].set_color(BLUE)
        hint = words("basta probar la contrapositiva", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, hint))
        self.play(m.TransformMatchingTex(claim, flipped), run_time=1.6)
        self.wait(1)

        steps = m.VGroup(
            tex(r"n = 2k + 1", size=44),
            tex(r"n^2 = 4k^2 + 4k + 1", size=44),
            tex(r"n^2 = 2\,(2k^2 + 2k) + 1", size=44),
        ).arrange(m.DOWN, aligned_edge=m.LEFT, buff=0.45).move_to(m.DOWN * 0.6)
        for step in steps:
            self.play(m.Write(step))
            self.wait(0.8)
        box = m.SurroundingRectangle(steps[2], color=AMBER, buff=0.15)
        odd = words("impar", size=34, color=AMBER).next_to(box, m.RIGHT, buff=0.4)
        self.play(m.Create(box), m.FadeIn(odd))
        self.wait(1.5)

        end = tex(r"(P \Rightarrow Q)", r"\;\equiv\;", r"(\neg Q \Rightarrow \neg P)", size=46, color=INK).to_edge(m.DOWN, buff=0.6)
        self.play(m.Write(end))
        self.wait(3)
