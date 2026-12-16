import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, INK

SIZE, WIDE, TOP, DROP = 16, 5.8, 1.75, 0.95


class Room(Piece):
    def construct(self):
        title = words("Sumar el árbol de llamadas por niveles", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        blocks = []
        for level in range(5):
            many = 2 ** level
            row = []
            for k in range(many):
                wide = WIDE / many
                box = m.Rectangle(width=wide - 0.07, height=0.6, color=BLUE, fill_color=BLUE, fill_opacity=0.35, stroke_width=2)
                row.append(m.VGroup(box, tex(str(SIZE // many), size=34 if level < 4 else 26)).move_to([-3.65 + wide * (k + 0.5) - WIDE / 2, TOP - DROP * level, 0]))
            blocks.append(row)
        formula = tex(r"T(n) = 2\,T(n/2) + n", size=46, color=BLUE).move_to([3.8, 2.1, 0])
        meaning = words("dos mitades, y recorrer los $n$", size=28, color=BLUE).move_to([3.8, 1.6, 0])
        self.play(m.FadeIn(title), m.FadeIn(formula), m.FadeIn(meaning), m.FadeIn(blocks[0][0]))
        self.wait(0.4)
        for level in range(1, 5):
            moves = []
            for k, block in enumerate(blocks[level]):
                moves.append(m.TransformFromCopy(blocks[level - 1][k // 2], block))
            self.play(*moves, run_time=0.8)
            self.wait(0.15)
        sums = [tex("16", size=34, color=AMBER).move_to([-0.35, TOP - DROP * level, 0]) for level in range(5)]
        self.play(m.LaggedStart(*[m.FadeIn(one) for one in sums], lag_ratio=0.4), run_time=1.2)
        each = words("cada nivel suma $n$, y hay $\\log_2 n + 1$", size=28, color=AMBER).move_to([3.8, 0.9, 0])
        total = tex(r"16 \cdot 5 = 80 \quad O(n \log n)", size=40, color=AMBER).move_to([3.8, 0.4, 0])
        self.play(m.FadeIn(each), m.FadeIn(total))
        self.wait(1.3)
        self.play(*[m.FadeOut(one) for one in sums], run_time=0.4)
        plans = [
            (r"T(n) = 2\,T(n/2) + 1", "dos mitades, y un solo paso", r"31 = 2n - 1 \quad O(n)", GREEN, lambda level, k: True, -0.4),
            (r"T(n) = T(n/2) + 1", "una sola mitad, y un paso", r"5 = \log_2 n + 1 \quad O(\log n)", ORANGE, lambda level, k: k == 0, -2.0),
        ]
        flat = [(level, k, block) for level, row in enumerate(blocks) for k, block in enumerate(row)]
        for text, sense, result, color, keeps, y in plans:
            kept = [block for level, k, block in flat if keeps(level, k)]
            assert len(kept) == int(result.split(" ")[0])
            self.play(m.FadeIn(tex(text, size=40, color=color).move_to([3.8, y, 0])), m.FadeIn(words(sense, size=28, color=color).move_to([3.8, y - 0.45, 0])), run_time=0.6)
            moves = []
            for level, k, block in flat:
                shade = color if keeps(level, k) else DIM
                spot = block.get_center()
                fresh = m.VGroup(m.Rectangle(width=block[0].width, height=0.6, color=shade, fill_color=shade, fill_opacity=0.35 if keeps(level, k) else 0.1, stroke_width=2).move_to(spot), tex("1" if keeps(level, k) else "", size=34 if level < 4 else 26).move_to(spot) if keeps(level, k) else m.Dot(spot, radius=0.001, color=DIM))
                moves.append(m.FadeOut(block))
                moves.append(m.FadeIn(fresh))
                flat[flat.index((level, k, block))] = (level, k, fresh)
            self.play(*moves, run_time=0.9)
            self.play(m.FadeIn(tex(result, size=38, color=color).move_to([3.8, y - 0.9, 0])), run_time=0.5)
            self.wait(1)
        end = words("Importa cuántas llamadas salen y cuánto hace cada una", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
