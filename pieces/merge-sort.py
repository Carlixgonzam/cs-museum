import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, INK

VALUES = [7, 2, 9, 4, 8, 1, 6, 3]
LEVELS = [1.75, 0.45, -0.85, -2.15]
STEP = 0.56


def spot(level, k):
    block = 8 >> level
    return [-3.5 + STEP * (k - 3.5) + 0.24 * ((k // block) - ((1 << level) - 1) / 2) * (1.6 if level == 1 else 1), LEVELS[level], 0]


class Room(Piece):
    def construct(self):
        title = words("Partir, ordenar cada parte y mezclar", size=36, color=MUTED).to_edge(m.UP, buff=0.5)

        def tile(value, level, k, color=BLUE):
            return m.VGroup(m.Square(side_length=0.5, color=color, fill_color=color, fill_opacity=0.3, stroke_width=3), tex(str(value), size=34)).move_to(spot(level, k)).set_z_index(2)

        tiles = [tile(value, 0, k) for k, value in enumerate(VALUES)]
        self.play(m.FadeIn(title), *[m.FadeIn(one) for one in tiles])
        split = words("se parte a la mitad hasta que quede uno", size=28, color=BLUE).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(split))
        for level in range(1, 4):
            self.play(*[one.animate.move_to(spot(level, k)) for k, one in enumerate(tiles)], run_time=0.8)
            self.wait(0.15)
        one = words("una lista de uno ya está ordenada", size=28, color=MUTED).move_to([3.8, 1.6, 0])
        self.play(m.FadeIn(one))
        self.wait(0.5)
        mix = m.VGroup(
            words("para mezclar dos listas ordenadas", size=28, color=GREEN).move_to([3.8, 0.8, 0]),
            words("basta comparar las dos primeras", size=28, color=GREEN).move_to([3.8, 0.3, 0]),
        )
        self.play(m.FadeIn(mix))
        values, compared = list(VALUES), 0
        for level in (2, 1, 0):
            block = 8 >> level
            trail = [m.VGroup(m.Square(side_length=0.5, color=DIM, stroke_width=2), tex(str(value), size=34, color=MUTED)).move_to(spot(level + 1, k)) for k, value in enumerate(values)]
            self.add(*trail)
            plans = []
            for start in range(0, 8, block):
                a, b, out = start, start + block // 2, start
                moves = []
                while a < start + block // 2 or b < start + block:
                    both = a < start + block // 2 and b < start + block
                    compared += both
                    if b == start + block or (a < start + block // 2 and values[a] < values[b]):
                        pick, a = a, a + 1
                    else:
                        pick, b = b, b + 1
                    moves.append((pick, out, both))
                    out += 1
                plans.append(moves)
            pace = {2: 0.5, 1: 0.5, 0: 0.5}[level]
            for turn in range(block):
                pairs = [moves[turn] for moves in plans]
                if level == 0:
                    pick, out, both = pairs[0]
                    if both:
                        left = [p for p, _, _ in plans[0][turn:] if p < 4][0]
                        right = [p for p, _, _ in plans[0][turn:] if p >= 4][0]
                        rings = [m.Square(side_length=0.58, color=AMBER, stroke_width=5).move_to(tiles[p].get_center()).set_z_index(4) for p in (left, right)]
                        self.play(*[m.FadeIn(ring) for ring in rings], run_time=0.2)
                        self.wait(0.15)
                        self.play(tiles[pick].animate.move_to(spot(0, out)), *[m.FadeOut(ring) for ring in rings], run_time=pace)
                        continue
                self.play(*[tiles[pick].animate.move_to(spot(level, out)) for pick, out, _ in pairs], run_time=pace)
            fresh_tiles, fresh_values = [None] * 8, [0] * 8
            for moves in plans:
                for pick, out, _ in moves:
                    fresh_tiles[out], fresh_values[out] = tiles[pick], values[pick]
            tiles, values = fresh_tiles, fresh_values
            self.wait(0.2)
        assert values == sorted(VALUES)
        self.play(*[one[0].animate.set_stroke(GREEN) for one in tiles], run_time=0.4)
        cost = m.VGroup(
            words("3 niveles, y en cada uno se mueven los 8", size=28).move_to([3.8, -0.55, 0]),
            tex(r"n \log_2 n = 8 \cdot 3 = 24", size=42, color=AMBER).move_to([3.8, -1.15, 0]),
        )
        self.play(m.FadeIn(cost))
        self.wait(0.8)
        law = m.VGroup(
            words("no importa cómo venga la lista,", size=28).move_to([3.8, -1.95, 0]),
            words("pero pide otro espacio de tamaño $n$", size=28, color=ORANGE).move_to([3.8, -2.45, 0]),
        )
        self.play(m.FadeIn(law))
        self.wait(1.4)
        end = words("Mezclar dos listas ordenadas es fácil: ahí está el truco", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
