import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED

SIZE = 0.8
FILLED = {(1, 2), (2, 3), (2, 4), (3, 1), (4, 2)}


def spot(x, y):
    return [-4.2 + (y - 1) * SIZE, 1.1 - (x - 1) * SIZE, 0]


class Room(Piece):
    def construct(self):
        title = words("Casilla llena: $x$ está relacionado con $y$", size=32, color=MUTED).to_edge(m.UP, buff=0.6)
        squares = {}
        for x in range(1, 5):
            for y in range(1, 5):
                square = m.Square(side_length=SIZE, stroke_color=DIM, stroke_width=2).move_to(spot(x, y))
                if (x, y) in FILLED:
                    square.set_fill(BLUE, opacity=0.85)
                squares[(x, y)] = square
        grid = m.VGroup(*squares.values())
        rows = m.VGroup(*[tex(str(x), size=30, color=MUTED).next_to(squares[(x, 1)], m.LEFT, buff=0.3) for x in range(1, 5)])
        cols = m.VGroup(*[tex(str(y), size=30, color=MUTED).next_to(squares[(1, y)], m.UP, buff=0.25) for y in range(1, 5)])
        x_name = tex("x", size=32, color=MUTED).next_to(rows, m.DOWN, buff=0.35)
        y_name = tex("y", size=32, color=MUTED).next_to(cols, m.RIGHT, buff=0.35)
        self.play(m.FadeIn(title))
        self.play(m.Create(grid), m.FadeIn(rows), m.FadeIn(cols), m.FadeIn(x_name), m.FadeIn(y_name), run_time=1.5)
        self.wait(1)

        first = tex(r"\forall x\ \exists y\ R(x, y)", size=44).move_to([3.6, 1.3, 0])
        self.play(m.Write(first))
        marks = m.VGroup()
        for x in range(1, 5):
            band = m.SurroundingRectangle(m.VGroup(*[squares[(x, y)] for y in range(1, 5)]), color=AMBER, buff=0.05)
            self.play(m.Create(band), run_time=0.5)
            hit = min(y for y in range(1, 5) if (x, y) in FILLED)
            mark = m.Dot(squares[(x, hit)].get_center(), radius=0.12, color=GREEN)
            marks.add(mark)
            self.play(m.FadeIn(mark, scale=0.5), run_time=0.4)
            self.play(m.FadeOut(band), run_time=0.3)
        yes = words("cada fila tiene una: verdadero", size=30, color=GREEN).next_to(first, m.DOWN, buff=0.35)
        self.play(m.FadeIn(yes))
        self.wait(1.5)

        second = tex(r"\exists y\ \forall x\ R(x, y)", size=44).move_to([3.6, -0.9, 0])
        self.play(m.FadeOut(marks), m.Write(second))
        for y in range(1, 5):
            band = m.SurroundingRectangle(m.VGroup(*[squares[(x, y)] for x in range(1, 5)]), color=AMBER, buff=0.05)
            self.play(m.Create(band), run_time=0.5)
            gaps = m.VGroup(*[
                m.Cross(squares[(x, y)], stroke_color=RED, stroke_width=4).scale(0.5)
                for x in range(1, 5)
                if (x, y) not in FILLED
            ])
            self.play(m.Create(gaps), run_time=0.5)
            self.play(m.FadeOut(band), m.FadeOut(gaps), run_time=0.3)
        no = words("ninguna columna completa: falso", size=30, color=RED).next_to(second, m.DOWN, buff=0.35)
        self.play(m.FadeIn(no))
        self.wait(1)

        end = words("Cambiar el orden de los cuantificadores cambia lo que se dice", size=32).to_edge(m.DOWN, buff=0.6)
        self.play(m.FadeIn(end))
        self.wait(3)
