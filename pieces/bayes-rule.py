import random
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

SIDE, LEFT, TOP = 4.6, -5.8, 2.35
CELL = SIDE / 100
SICK, STIFF, FALSE = 0.0001, 0.8, 0.01


def spot(cell):
    return [LEFT + CELL * (cell % 100 + 0.5), TOP - CELL * (cell // 100 + 0.5), 0]


def person(place, color, size=CELL * 1.5):
    return m.Square(side_length=size, color=color, fill_color=color, fill_opacity=1, stroke_width=0).move_to(place)


class Room(Piece):
    def construct(self):
        title = words("Cuello tenso: ¿será meningitis?", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        crowd = m.Square(side_length=SIDE, color=MUTED, fill_color=DIM, fill_opacity=0.45, stroke_width=3).move_to([LEFT + SIDE / 2, TOP - SIDE / 2, 0])
        grid = m.VGroup(*[m.Line([LEFT + SIDE * k / 10, TOP, 0], [LEFT + SIDE * k / 10, TOP - SIDE, 0], color=DIM, stroke_width=1) for k in range(1, 10)], *[m.Line([LEFT, TOP - SIDE * k / 10, 0], [LEFT + SIDE, TOP - SIDE * k / 10, 0], color=DIM, stroke_width=1) for k in range(1, 10)])
        count = words(r"$10\,000$ personas, 100 en cada cuadro", size=28, color=MUTED).move_to([-3.5, -2.65, 0])
        self.play(m.FadeIn(title), m.FadeIn(crowd), m.FadeIn(grid), m.FadeIn(count))
        known = [(r"P(+m) = 0.0001", "una la tiene", RED), (r"P(+s \mid +m) = 0.8", "cuello tenso si la tiene", RED), (r"P(+s \mid -m) = 0.01", "cuello tenso si no", AMBER)]
        draw = random.Random(11)
        cells = draw.sample(range(10000), 101)
        ill = 4237
        cells = [cell for cell in cells if cell != ill][:100]
        sick = person(spot(ill), RED, CELL * 2.4).set_z_index(4)
        ring = m.Circle(radius=0.24, color=RED, stroke_width=4).move_to(spot(ill)).set_z_index(4)
        healthy = [person(spot(cell), AMBER) for cell in cells]
        for k, (text, note, color) in enumerate(known):
            y = 2.1 - 0.5 * k
            row = m.VGroup(tex(text, size=34, color=color).move_to([2.45, y, 0]), words(note, size=26, color=MUTED).move_to([5.45, y, 0]))
            self.play(m.FadeIn(row), run_time=0.6)
            if k == 0:
                self.play(m.FadeIn(sick), m.FadeIn(ring), run_time=0.6)
            if k == 2:
                self.play(m.LaggedStart(*[m.FadeIn(one) for one in healthy], lag_ratio=0.01), run_time=1.4)
            self.wait(0.6)
        wide = words(r"1\% de $9\,999$ sanos: unas 100 personas", size=28, color=AMBER).move_to([3.8, 0.35, 0])
        self.play(m.FadeIn(wide))
        self.wait(1)
        gap = 0.42
        corner = (-3.5 - 4.5 * gap, 2.0)
        self.play(m.FadeOut(crowd), m.FadeOut(grid), m.FadeOut(ring), m.FadeOut(count), run_time=0.5)
        moves = [one.animate.scale(0.3 / (CELL * 1.5)).move_to([corner[0] + gap * (k % 10), corner[1] - gap * (k // 10), 0]) for k, one in enumerate(healthy)]
        self.play(*moves, sick.animate.scale(0.3 / (CELL * 2.4)).move_to([corner[0] + gap * 10 + 0.25, corner[1], 0]), run_time=1.6)
        close = words("los que tienen el cuello tenso", size=28, color=MUTED).move_to([-3.5, -2.35, 0])
        few = words("unos 100 sanos y, a lo sumo, 1 enfermo", size=28, color=INK).move_to([-3.5, -2.85, 0])
        self.play(m.FadeIn(close), m.FadeIn(few))
        self.wait(1)
        law = tex(r"P(m \mid s) = \frac{P(s \mid m) \, P(m)}{P(s)}", size=40, color=GREEN).move_to([3.8, -0.55, 0])
        self.play(m.FadeIn(law))
        self.wait(0.7)
        result = STIFF * SICK / (STIFF * SICK + FALSE * (1 - SICK))
        sums = tex(r"\frac{0.8 \cdot 0.0001}{0.8 \cdot 0.0001 + 0.01 \cdot 0.9999} = ", f"{result:.4f}", size=34).move_to([3.8, -1.65, 0])
        sums[1].set_color(GREEN)
        self.play(m.FadeIn(sums))
        self.wait(0.8)
        ratio = m.VGroup(words(f"el riesgo se multiplicó por {result / SICK:.0f},", size=28).move_to([3.8, -2.5, 0]), words(r"y aun así no llega al 1\%", size=28).move_to([3.8, -2.95, 0]))
        self.play(m.FadeIn(ratio))
        self.wait(1.5)
        end = words("Si la causa es rara, la señal casi siempre viene de otra", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
