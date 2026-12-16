import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

GRID = ["10110", "11010", "00101", "10100", "01101"]
LEFT, STEP, TOP, DROP, FLOOR = -5.3, 0.78, 1.5, 0.6, -2.0


def spot(row, column):
    return [LEFT + STEP * column, FLOOR if row == 5 else TOP - DROP * row, 0]


def answer(value):
    return words("sí" if value else "no", size=30, color=GREEN if value else RED)


class Room(Piece):
    def construct(self):
        title = words("¿Este programa se detiene?", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        guess = m.VGroup(words("supongamos que $H$ siempre sabe responder", size=28).move_to([3.8, 2.1, 0]), words("si un programa para con una entrada", size=28).move_to([3.8, 1.6, 0]))
        self.play(m.FadeIn(title), m.FadeIn(guess))
        rows = m.VGroup(*[tex(f"P_{k + 1}", size=36, color=BLUE).move_to([LEFT - 0.95, TOP - DROP * k, 0]) for k in range(5)])
        columns = m.VGroup(*[tex(f"P_{k + 1}", size=36, color=MUTED).move_to([LEFT + STEP * k, TOP + 0.7, 0]) for k in range(5)])
        cells = [[answer(GRID[i][j] == "1").move_to(spot(i, j)) for j in range(5)] for i in range(5)]
        ask = words("¿para el de la fila si lee el de la columna?", size=28, color=MUTED).move_to([-3.5, -2.85, 0])
        self.play(m.FadeIn(rows), m.FadeIn(columns), m.FadeIn(ask))
        self.play(m.LaggedStart(*[m.FadeIn(cell) for row in cells for cell in row], lag_ratio=0.04), run_time=1.5)
        self.wait(0.8)
        build = words("con $H$ se arma otro programa, $D$:", size=28, color=AMBER).move_to([3.8, 0.8, 0])
        same = words("si $P$ para al leerse a sí mismo, $D$ sigue", size=28, color=RED).move_to([3.8, 0.3, 0])
        other = words("si $P$ no para, $D$ para", size=28, color=GREEN).move_to([3.8, -0.2, 0])
        self.play(m.FadeIn(build))
        self.play(m.FadeIn(same))
        self.play(m.FadeIn(other))
        dots = tex(r"\vdots", size=32, color=MUTED).move_to([LEFT - 0.95, -1.4, 0])
        name = tex("D", size=38, color=AMBER).move_to([LEFT - 0.95, FLOOR, 0])
        self.play(m.FadeIn(dots), m.FadeIn(name))
        for k in range(5):
            frame = m.Square(side_length=0.56, color=AMBER, stroke_width=4).move_to(spot(k, k))
            self.play(m.FadeIn(frame), run_time=0.35)
            self.play(m.FadeIn(answer(GRID[k][k] != "1").move_to(spot(5, k))), run_time=0.45)
        differ = words("$D$ contradice a cada fila en la diagonal", size=28, color=AMBER).move_to([3.8, -0.95, 0])
        self.play(m.FadeIn(differ))
        self.wait(0.8)
        last = tex("D", size=38, color=AMBER).move_to([LEFT + STEP * 5.1, TOP + 0.7, 0])
        doubt = m.VGroup(m.Square(side_length=0.56, color=RED, stroke_width=5), tex("?", size=38, color=RED)).move_to([LEFT + STEP * 5.1, FLOOR, 0])
        self.play(m.FadeIn(last), m.FadeIn(doubt))
        self.wait(0.4)
        knot = m.VGroup(words("¿y si $D$ se lee a sí mismo?", size=28).move_to([3.8, -1.6, 0]), words("si para, sigue; si sigue, para", size=30, color=RED).move_to([3.8, -2.15, 0]))
        self.play(m.FadeIn(knot[0]))
        self.play(m.FadeIn(knot[1]))
        self.wait(0.8)
        none = words("entonces $H$ no puede existir", size=30, color=GREEN).move_to([3.8, -2.85, 0])
        self.play(m.FadeIn(none))
        self.wait(1.3)
        end = words("Ningún programa sabe siempre si otro se va a detener", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
