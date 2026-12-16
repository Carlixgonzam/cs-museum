import manimgx as m
from style import Piece, tex, words, MUTED, DEEP, TEAL, GREEN, BLUE, AMBER

SIDE = 5.2
CORNER = (-6.1, -3.0)


def block(x, y, size, color):
    return m.Square(side_length=size, color="#000000", stroke_width=2, fill_color=color, fill_opacity=0.95).move_to([x + size / 2, y + size / 2, 0])


class Room(Piece):
    def construct(self):
        title = words("Sumar infinitos números y obtener un tercio", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        frame = m.Square(side_length=SIDE, color=MUTED, stroke_width=3).move_to([CORNER[0] + SIDE / 2, CORNER[1] + SIDE / 2, 0])
        unit = words("un cuadrado de área 1", size=30, color=MUTED).move_to([3.8, 2.45, 0])
        self.play(m.FadeIn(title), m.FadeIn(frame), m.FadeIn(unit))
        x, y, size = CORNER[0], CORNER[1], SIDE
        total = m.ValueTracker(0)
        number = m.always_redraw(lambda: m.DecimalNumber(total.get_value(), num_decimal_places=6, font_size=58, color=AMBER).move_to([3.8, 0.5, 0]))
        terms = tex(r"\frac{1}{4}", r"+ \frac{1}{16}", r"+ \frac{1}{64}", r"+ \frac{1}{256}", r"+ \cdots", size=44).move_to([3.8, 1.5, 0])
        self.play(m.FadeIn(number))
        gold, rest = m.VGroup(), m.VGroup()
        reached = 0
        for k in range(9):
            size /= 2
            reached += 0.25 ** (k + 1)
            mine = block(x, y + size, size, AMBER)
            others = m.VGroup(block(x, y, size, DEEP), block(x + size, y, size, TEAL))
            pace = 1.2 if k < 2 else 0.7 if k < 4 else 0.35
            shown = [m.FadeIn(terms[k])] if k < 5 else []
            self.play(m.FadeIn(others), m.FadeIn(mine), total.animate.set_value(reached), *shown, run_time=pace)
            gold.add(mine)
            rest.add(others)
            x, y = x + size, y + size
        self.wait(0.6)
        why = words("de cada tres cuadrados iguales, uno es amarillo", size=28, color=MUTED).move_to([3.8, -0.25, 0])
        self.play(m.FadeIn(why))
        self.play(*[part.animate.set_fill(opacity=0.25) for part in rest], run_time=0.8)
        third = tex(r"\sum_{n=1}^{\infty} \frac{1}{4^n} = \frac{1}{3}", size=48, color=AMBER).move_to([3.8, -1.3, 0])
        self.play(m.FadeIn(third))
        self.play(*[part.animate.set_fill(opacity=0.95) for part in rest], run_time=0.8)
        law = tex(r"\sum_{n=0}^{\infty} a r^n = \frac{a}{1 - r}, \quad \lvert r \rvert < 1", size=40, color=GREEN).move_to([3.8, -2.75, 0])
        self.play(m.FadeIn(law))
        self.wait(1)
        end = words("Una serie converge si sus sumas parciales se acercan a un número", size=34).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
