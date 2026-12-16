import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, INK

VALUES = [9, 4, 12, 2, 10, 6, 1, 11, 3, 8, 5, 7]
STEP, LEFT, FLOOR, TALL = 0.5, -6.25, -1.75, 0.27


class Room(Piece):
    def construct(self):
        title = words("Poner un número en su puesto", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        values, seen = list(VALUES), 0

        def x(k):
            return LEFT + STEP * k

        def bar(value):
            block = m.Rectangle(width=0.4, height=TALL * value, color=BLUE, fill_color=BLUE, fill_opacity=0.75, stroke_width=0)
            block.move_to([0, FLOOR + TALL * value / 2, 0])
            return m.VGroup(block, tex(str(value), size=26).move_to([0, FLOOR - 0.28, 0]))

        bars = [bar(value).shift([x(k), 0, 0]) for k, value in enumerate(values)]
        self.play(m.FadeIn(title), *[m.FadeIn(one) for one in bars])

        def paint(k, color):
            return bars[k][0].animate.set_color(color)

        def swap(i, j, pace):
            if i == j:
                return
            self.play(bars[i].animate.shift([x(j) - x(i), 0, 0]), bars[j].animate.shift([x(i) - x(j), 0, 0]), run_time=pace)
            bars[i], bars[j] = bars[j], bars[i]
            values[i], values[j] = values[j], values[i]

        first = words("el último es el pivote", size=30, color=AMBER).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(first), paint(len(values) - 1, AMBER))
        sides = m.VGroup(
            words("$i$ busca uno mayor que el pivote", size=28).move_to([3.8, 1.4, 0]),
            words("$j$ busca uno menor, y se cambian", size=28).move_to([3.8, 0.9, 0]),
        )
        low, high = 0, len(values) - 2
        left = tex("i", size=38).move_to([x(low), FLOOR - 0.75, 0])
        right = tex("j", size=38).move_to([x(high), FLOOR - 0.75, 0])
        self.play(m.FadeIn(sides), m.FadeIn(left), m.FadeIn(right))
        pivot = values[-1]
        while low <= high:
            while low <= high and values[low] < pivot:
                low += 1
            while low <= high and values[high] > pivot:
                high -= 1
            self.play(left.animate.move_to([x(low), FLOOR - 0.75, 0]), right.animate.move_to([x(high), FLOOR - 0.75, 0]), run_time=0.6)
            if low <= high:
                swap(low, high, 0.6)
                low, high = low + 1, high - 1
        self.play(m.FadeOut(left), m.FadeOut(right), run_time=0.3)
        swap(low, len(values) - 1, 0.8)
        self.play(paint(low, GREEN), *[paint(k, ORANGE) for k in range(low + 1, len(values))])
        fixed = m.VGroup(
            words("menores a un lado, mayores al otro:", size=28).move_to([3.8, 0.15, 0]),
            words("el 7 ya no se vuelve a mover", size=28, color=GREEN).move_to([3.8, -0.35, 0]),
        )
        self.play(m.FadeIn(fixed))
        self.wait(1)

        def split(start, stop):
            pivot, low, high, moves = values[stop], start, stop - 1, []
            while low <= high:
                while low <= high and values[low] < pivot:
                    low += 1
                while low <= high and values[high] > pivot:
                    high -= 1
                if low <= high:
                    moves.append((low, high))
                    values[low], values[high] = values[high], values[low]
                    low, high = low + 1, high - 1
            values[low], values[stop] = values[stop], values[low]
            moves.append((low, stop))
            return low, moves

        pending = [(0, low - 1), (low + 1, len(values) - 1)]
        again = words("y lo mismo con cada lado", size=28, color=MUTED).move_to([3.8, -1.05, 0])
        self.play(m.FadeIn(again), run_time=0.5)
        while pending:
            following, spots = [], {}
            for start, stop in pending:
                if start > stop:
                    continue
                before = {id(bars[k]): k for k in range(start, stop + 1)}
                middle, moves = split(start, stop)
                for i, j in moves:
                    bars[i], bars[j] = bars[j], bars[i]
                for k in range(start, stop + 1):
                    spots[k] = before[id(bars[k])]
                following += [(start, middle - 1), (middle + 1, stop)]
                spots[middle] = (spots[middle], True)
            moves = []
            for k, old in spots.items():
                done = isinstance(old, tuple)
                old = old[0] if done else old
                if k != old:
                    moves.append(bars[k].animate.shift([x(k) - x(old), 0, 0]))
            if moves:
                self.play(*moves, run_time=0.8)
            fresh = [paint(k, GREEN) for k, old in spots.items() if isinstance(old, tuple)]
            if fresh:
                self.play(*fresh, run_time=0.4)
            pending = following
        self.wait(0.4)
        count = m.VGroup(
            words("comparaciones con $n = 1000$:", size=28, color=MUTED).move_to([3.8, -1.75, 0]),
            words("unas 11 mil en promedio, $O(n \\log n)$", size=28, color=GREEN).move_to([3.8, -2.25, 0]),
            words("499 500 si ya venía ordenada, $O(n^2)$", size=28, color=ORANGE).move_to([3.8, -2.75, 0]),
        )
        self.play(m.FadeIn(count))
        self.wait(1.5)
        end = words("Cada pivote cae en su puesto y parte el problema en dos", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
