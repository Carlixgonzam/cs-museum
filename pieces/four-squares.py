import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, AMBER, RED, GREEN

UNIT = 0.32
COLORS = [BLUE, TEAL, AMBER, GREEN]
CASES = [(7, [2, 1, 1, 1]), (15, [3, 2, 1, 1]), (23, [3, 3, 2, 1]), (31, [5, 2, 1, 1])]


def blocks(sides):
    group = m.VGroup()
    for side, color in zip(sides, COLORS):
        if side == 0:
            continue
        square = m.VGroup(*[
            m.Square(UNIT, stroke_color=INK, stroke_width=1, fill_color=color, fill_opacity=0.8).move_to([c * UNIT, -r * UNIT, 0])
            for r in range(side) for c in range(side)
        ])
        group.add(square)
    group.arrange(m.RIGHT, buff=0.3, aligned_edge=m.DOWN)
    return group


class Room(Piece):
    def construct(self):
        title = words("7 no es suma de tres cuadrados", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        self.play(m.FadeIn(title))
        tries = m.VGroup(
            tex(r"4 + 1 + 1 = 6", size=38, color=RED),
            tex(r"4 + 4 = 8", size=38, color=RED),
            tex(r"4 + 1 + 1 + 1 = 7", size=38, color=GREEN),
        ).arrange(m.DOWN, buff=0.4).move_to(m.UP * 0.8)
        for item in tries:
            self.play(m.FadeIn(item), run_time=0.7)
            self.wait(0.4)
        self.wait(0.8)
        self.play(m.FadeOut(tries))

        second = words("con cuatro siempre alcanza", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, second))
        current = None
        label = None
        for n, sides in CASES:
            picture = blocks(sides).move_to(m.UP * 0.3)
            text = tex(rf"{n} = " + " + ".join(f"{s}^2" for s in sides), size=42).move_to(m.DOWN * 2.0)
            if current is None:
                self.play(m.FadeIn(picture), m.Write(text))
                current, label = picture, text
            else:
                self.play(m.FadeOut(current), m.FadeIn(picture), m.Transform(label, text))
                current = picture
            self.wait(1.2)
        end = words("Lagrange: todo natural es suma de cuatro cuadrados", size=34).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, end))
        self.wait(3)
