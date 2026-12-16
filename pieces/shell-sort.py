import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, PURPLE, INK

VALUES = [11, 9, 12, 7, 10, 5, 8, 2, 3, 6, 1, 4]
STEP, LEFT, FLOOR, TALL = 0.52, -6.35, -1.6, 0.27
SHADES = [BLUE, ORANGE, PURPLE, AMBER]


def insertion(row, gap):
    row, moves = list(row), []
    for k in range(gap, len(row)):
        j = k
        while j >= gap and row[j - gap] > row[j]:
            row[j - gap], row[j] = row[j], row[j - gap]
            moves.append(j)
            j -= gap
    return row, moves


class Room(Piece):
    def construct(self):
        title = words("Inserción, pero dando saltos", size=36, color=MUTED).to_edge(m.UP, buff=0.5)

        def x(k):
            return LEFT + STEP * k

        def bar(value, k):
            block = m.Rectangle(width=0.42, height=TALL * value, color=BLUE, fill_color=DIM, fill_opacity=1, stroke_width=0)
            return m.VGroup(block.move_to([x(k), FLOOR + TALL * value / 2, 0]), tex(str(value), size=26).move_to([x(k), FLOOR - 0.28, 0]))

        bars = [bar(value, k) for k, value in enumerate(VALUES)]
        _, alone = insertion(VALUES, 1)
        why = m.VGroup(
            words("de a un puesto, el 1 tendría que dar", size=28, color=MUTED).move_to([3.8, 2.1, 0]),
            words("10 pasos para llegar al comienzo", size=28, color=MUTED).move_to([3.8, 1.65, 0]),
        )
        self.play(m.FadeIn(title), m.FadeIn(why), *[m.FadeIn(one) for one in bars])
        assert VALUES.index(1) == 10
        self.wait(0.9)
        first = words("salto 4: cuatro listas intercaladas", size=28).move_to([3.8, 0.9, 0])
        self.play(m.FadeIn(first), *[one[0].animate.set_fill(SHADES[k % 4]) for k, one in enumerate(bars)])
        self.wait(0.7)
        half, far = insertion(VALUES, 4)
        for group in range(4):
            spots = list(range(group, len(VALUES), 4))
            order = sorted(spots, key=lambda k: VALUES[k])
            lift = [bars[k].animate.shift([0, 0.35, 0]) for k in spots]
            self.play(*lift, run_time=0.25)
            self.play(*[bars[old].animate.shift([x(new) - x(old), 0, 0]) for new, old in zip(spots, order)], run_time=0.6)
            fresh = {new: bars[old] for new, old in zip(spots, order)}
            for new, one in fresh.items():
                bars[new] = one
            self.play(*[bars[k].animate.shift([0, -0.35, 0]) for k in spots], run_time=0.25)
        near = m.VGroup(
            words("cada color quedó en orden,", size=28).move_to([3.8, 0.4, 0]),
            words(f"con {len(far)} cambios, y todo está cerca", size=28).move_to([3.8, -0.05, 0]),
        )
        self.play(m.FadeIn(near))
        self.wait(0.8)
        second = words("salto 1: la inserción de siempre", size=28, color=GREEN).move_to([3.8, -0.8, 0])
        self.play(m.FadeIn(second), run_time=0.5)
        done, close = insertion(half, 1)
        for j in close:
            self.play(bars[j].animate.shift([-STEP, 0, 0]), bars[j - 1].animate.shift([STEP, 0, 0]), run_time=0.3)
            bars[j - 1], bars[j] = bars[j], bars[j - 1]
        assert done == sorted(VALUES)
        self.play(*[one[0].animate.set_fill(GREEN) for one in bars], run_time=0.5)
        cost = m.VGroup(
            words(f"en total, {len(far)} + {len(close)} = {len(far) + len(close)} cambios", size=28, color=GREEN).move_to([3.8, -1.55, 0]),
            words(f"solo con inserción serían {len(alone)}", size=28, color=ORANGE).move_to([3.8, -2.0, 0]),
            words("con listas largas: saltos 40, 13, 4, 1", size=28, color=MUTED).move_to([3.8, -2.7, 0]),
        )
        self.play(m.FadeIn(cost))
        self.wait(1.6)
        end = words("Primero lo grueso desde lejos, después lo fino", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
