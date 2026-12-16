import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

KEYS = [17, 22, 8, 5, 39, 4]
SIZES = [5, 11, 23]
LEFT, WIDE, HIGH, LOW, GAUGE = -6.55, 6.1, 1.6, 0.05, -2.4


def side(size):
    return {5: 0.62, 11: WIDE / 11, 23: WIDE / 12}[size]


def home(table, key, size):
    spot = key % size
    while spot in table:
        spot = (spot + 1) % size
    return spot


class Room(Piece):
    def construct(self):
        title = words("Una tabla que no se deja llenar", size=36, color=MUTED).to_edge(m.UP, buff=0.5)

        def place(k, size, y):
            return [LEFT + side(size) * (k % 12 + 0.5), y - 0.88 * (k // 12), 0]

        def row(size, y):
            cells = m.VGroup(*[m.Square(side_length=side(size), color=MUTED, stroke_width=2.5).move_to(place(k, size, y)) for k in range(size)])
            marks = m.VGroup(*[tex(str(k), size=24, color=MUTED).move_to(place(k, size, y + side(size) / 2 + 0.16)) for k in range(size)])
            return m.VGroup(cells, marks)

        def digit(key, size, k, y):
            return tex(str(key), size=34 if size == 5 else 30, color=GREEN).move_to(place(k, size, y))

        bar = m.Rectangle(width=WIDE, height=0.34, color=MUTED, stroke_width=3).move_to([LEFT + WIDE / 2, GAUGE, 0])
        mark = m.DashedLine([LEFT + WIDE / 2, GAUGE + 0.4, 0], [LEFT + WIDE / 2, GAUGE - 0.4, 0], color=RED, stroke_width=4)
        limit = words("límite: 0.5", size=24, color=RED).move_to([LEFT + WIDE / 2, GAUGE - 0.65, 0])
        load = tex(r"\alpha = \frac{n}{N}", size=48, color=AMBER).move_to([3.8, 1.9, 0])
        sense = words("qué tan llena está la tabla", size=28, color=MUTED).move_to([3.8, 1.15, 0])
        size = SIZES[0]
        board, table, digits = row(size, HIGH), {}, {}

        def level(count, size):
            share = count / size
            return m.Rectangle(width=max(WIDE * share, 0.01), height=0.34, color=AMBER, fill_color=AMBER, fill_opacity=0.7, stroke_width=0).move_to([LEFT + WIDE * share / 2, GAUGE, 0]).set_z_index(-1)

        def ratio(count, size):
            return tex(rf"\alpha = {count}/{size} = {count / size:.2f}", size=40, color=RED if count / size > 0.5 else AMBER).move_to([LEFT + WIDE / 2, GAUGE + 0.72, 0])

        fill, number = level(0, size), ratio(0, size)
        self.play(m.FadeIn(title), *[m.FadeIn(part) for part in (board, bar, mark, limit, load, sense, fill, number)])
        told = False
        for key in KEYS:
            spot = home(table, key, size)
            table[spot] = key
            digits[key] = digit(key, size, spot, HIGH)
            fresh, count = level(len(table), size), ratio(len(table), size)
            self.play(m.FadeIn(digits[key], shift=[0, -0.3, 0]), m.Transform(fill, fresh), m.FadeOut(number), m.FadeIn(count), run_time=0.6)
            number = count
            self.wait(0.15)
            if len(table) / size > 0.5:
                bigger = SIZES[SIZES.index(size) + 1]
                if not told:
                    rule = m.VGroup(
                        words("si se pasa, se hace otra de más del doble", size=28).move_to([3.8, 0.3, 0]),
                        words("(5, 11, 23: siempre un primo)", size=28, color=MUTED).move_to([3.8, -0.15, 0]),
                    )
                    self.play(m.FadeIn(rule))
                following = row(bigger, LOW)
                self.play(m.FadeIn(following), run_time=0.5)
                if not told:
                    self.play(m.FadeIn(m.VGroup(words("la casilla depende de $N$, así que", size=28, color=GREEN).move_to([3.8, -0.95, 0]), words("cada llave se vuelve a ubicar", size=28, color=GREEN).move_to([3.8, -1.4, 0]))))
                    told = True
                moved, spots = {}, {}
                for spot in sorted(table):
                    one = table[spot]
                    spots[one] = home(moved, one, bigger)
                    moved[spots[one]] = one
                    note = tex(rf"{one} \bmod {bigger} = {one % bigger}", size=34, color=GREEN).move_to([LEFT + WIDE / 2, LOW + 0.8, 0])
                    landed = digit(one, bigger, spots[one], LOW)
                    self.play(m.FadeIn(note), m.Transform(digits[one], landed), run_time=0.5)
                    self.wait(0.1)
                    self.remove(note)
                table, size = moved, bigger
                fresh, count = level(len(table), size), ratio(len(table), size)
                self.play(m.FadeOut(board), m.Transform(fill, fresh), m.FadeOut(number), m.FadeIn(count), run_time=0.5)
                number = count
                self.play(*[part.animate.shift([0, HIGH - LOW, 0]) for part in (following, *digits.values())], run_time=0.5)
                board = following
        self.wait(0.4)
        cost = m.VGroup(
            words("rehacerla cuesta $O(n)$, pero casi nunca pasa:", size=28).move_to([3.8, -2.2, 0]),
            words("en promedio, guardar y buscar cuestan $O(1)$", size=28, color=AMBER).move_to([3.8, -2.7, 0]),
        )
        self.play(m.FadeIn(cost))
        self.wait(1.6)
        end = words("Con espacio de sobra, casi nadie choca", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
