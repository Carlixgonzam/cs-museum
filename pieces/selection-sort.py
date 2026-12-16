import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, INK

VALUES = [5, 3, 7, 1, 6, 4, 2]
STEP, LEFT, FLOOR, TALL = 0.82, -5.95, -1.7, 0.48


class Room(Piece):
    def construct(self):
        title = words("Buscar el menor de los que faltan", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        values, many = list(VALUES), len(VALUES)

        def x(k):
            return LEFT + STEP * k

        def bar(value, k):
            block = m.Rectangle(width=0.62, height=TALL * value, color=BLUE, fill_color=BLUE, fill_opacity=0.75, stroke_width=0)
            return m.VGroup(block.move_to([x(k), FLOOR + TALL * value / 2, 0]), tex(str(value), size=32).move_to([x(k), FLOOR - 0.32, 0]))

        bars = [bar(value, k) for k, value in enumerate(values)]
        rule = m.VGroup(
            words("se miran todos, se toma el menor", size=28).move_to([3.8, 2.1, 0]),
            words("y se cambia con el primero que falta", size=28).move_to([3.8, 1.65, 0]),
        )
        self.play(m.FadeIn(title), m.FadeIn(rule), *[m.FadeIn(one) for one in bars])
        finger = m.Triangle(color=INK, fill_color=INK, fill_opacity=1, stroke_width=0).scale(0.12).move_to([x(0), FLOOR - 0.72, 0])
        self.play(m.FadeIn(finger), run_time=0.3)
        label = words("cada punto es una comparación", size=24, color=MUTED).move_to([3.8, 1.0, 0])
        self.play(m.FadeIn(label), run_time=0.4)
        compared, swapped, dots = 0, 0, []
        for start in range(many - 1):
            pace = [0.3, 0.2, 0.15, 0.12, 0.12, 0.12][start]
            best = start
            finger.move_to([x(start), FLOOR - 0.72, 0])
            self.play(bars[start][0].animate.set_fill(AMBER).set_stroke(AMBER, width=0), run_time=0.2)
            for k in range(start + 1, many):
                compared += 1
                dot = m.Dot([2.45 + 0.45 * (k - 1), 0.5 - 0.4 * start, 0], radius=0.11, color=AMBER)
                dots.append(dot)
                moves = [finger.animate.move_to([x(k), FLOOR - 0.72, 0]), m.FadeIn(dot)]
                if values[k] < values[best]:
                    moves += [bars[best][0].animate.set_fill(BLUE), bars[k][0].animate.set_fill(AMBER)]
                    best = k
                self.play(*moves, run_time=pace)
            if best != start:
                swapped += 1
                self.play(bars[best].animate.shift([x(start) - x(best), 0, 0]), bars[start].animate.shift([x(best) - x(start), 0, 0]), run_time=0.45)
                bars[start], bars[best] = bars[best], bars[start]
                values[start], values[best] = values[best], values[start]
            self.play(bars[start][0].animate.set_fill(GREEN), run_time=0.2)
        self.play(bars[-1][0].animate.set_fill(GREEN), m.FadeOut(finger), run_time=0.3)
        assert values == sorted(VALUES) and compared == many * (many - 1) // 2
        twins = [m.Dot([2.45 + 0.45 * (k - 1), 0.5 - 0.4 * start, 0], radius=0.11, color=BLUE) for start in range(many) for k in range(1, start + 1)]
        self.play(*[m.FadeIn(twin) for twin in twins], run_time=0.7)
        half = tex(r"\frac{7 \cdot 6}{2} = 21 \quad \frac{n(n-1)}{2}", size=40, color=AMBER).move_to([3.8, -2.7, 0])
        self.play(m.FadeIn(half))
        self.wait(0.8)
        cost = words(f"21 comparaciones siempre, pero solo {swapped} cambios", size=28, color=GREEN).move_to([-3.5, -2.85, 0])
        self.play(m.FadeIn(cost))
        self.wait(1.5)
        end = words("Compara mucho y mueve poco, venga como venga la lista", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
