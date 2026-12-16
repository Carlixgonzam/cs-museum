import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, INK

STEP, LEFT, TALL = 0.85, -5.65, 0.36
RUNS = [([5, 2, 4, 6, 1, 3], -0.35, 0.28), ([1, 2, 4, 3, 5, 6], -2.75, 0.2)]


def inversions(row):
    return sum(a > b for k, a in enumerate(row) for b in row[k + 1:])


class Room(Piece):
    def construct(self):
        title = words("Como se ordenan las cartas en la mano", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        rule = m.VGroup(
            words("se toma el siguiente y se corre", size=28).move_to([3.8, 2.1, 0]),
            words("a la izquierda hasta su puesto", size=28).move_to([3.8, 1.65, 0]),
        )
        self.play(m.FadeIn(title), m.FadeIn(rule))

        def x(k):
            return LEFT + STEP * k

        def sort(start, floor, pace, tall):
            values = list(start)
            bars = []
            for k, value in enumerate(values):
                block = m.Rectangle(width=0.64, height=tall * value, color=BLUE, fill_color=BLUE, fill_opacity=0.75, stroke_width=0)
                bars.append(m.VGroup(block.move_to([x(k), floor + tall * value / 2, 0]), tex(str(value), size=30).move_to([x(k), floor - 0.28, 0])))
            self.play(*[m.FadeIn(one) for one in bars], run_time=0.6)
            self.play(bars[0][0].animate.set_fill(GREEN), run_time=0.25)
            moved = 0
            meter = tex("0", size=60, color=AMBER).move_to([5.75, floor + 1.0, 0])
            name = words("corrimientos", size=26, color=AMBER).move_to([3.7, floor + 1.0, 0])
            self.play(m.FadeIn(meter), m.FadeIn(name), run_time=0.3)
            for k in range(1, len(values)):
                self.play(bars[k][0].animate.set_fill(AMBER), run_time=0.2)
                j = k
                while j and values[j - 1] > values[j]:
                    moved += 1
                    fresh = tex(str(moved), size=60, color=AMBER).move_to(meter.get_center())
                    self.remove(meter)
                    self.add(fresh)
                    meter = fresh
                    self.play(bars[j].animate.shift([-STEP, 0, 0]), bars[j - 1].animate.shift([STEP, 0, 0]), run_time=pace)
                    bars[j - 1], bars[j] = bars[j], bars[j - 1]
                    values[j - 1], values[j] = values[j], values[j - 1]
                    j -= 1
                self.play(bars[j][0].animate.set_fill(GREEN), run_time=0.2)
            assert values == sorted(start) and moved == inversions(start)
            return moved

        sort(*RUNS[0], 0.38)
        sense = m.VGroup(
            words("cada corrimiento arregla una pareja", size=28).move_to([3.8, -0.15, 0]),
            words("que estaba al revés, como el 5 y el 2", size=28).move_to([3.8, -0.6, 0]),
        )
        self.play(m.FadeIn(sense))
        self.wait(0.9)
        almost = words("si ya viene casi ordenada:", size=28, color=MUTED).move_to([3.8, -1.2, 0])
        self.play(m.FadeIn(almost), run_time=0.5)
        sort(*RUNS[1], 0.24)
        cost = m.VGroup(
            words("casi en orden, casi $n$ pasos;", size=28, color=GREEN).move_to([3.8, -2.45, 0]),
            words("al revés del todo, $\\frac{n(n-1)}{2}$ corrimientos", size=28, color=ORANGE).move_to([3.8, -2.95, 0]),
        )
        self.play(m.FadeIn(cost))
        self.wait(1.5)
        end = words("Trabaja tanto como desordenada esté la lista", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
