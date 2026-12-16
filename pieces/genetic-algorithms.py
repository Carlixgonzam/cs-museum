import math
import random
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

FIRST, SECOND = [2, 6, 3, 7, 6, 5, 5, 4], [1, 7, 6, 5, 4, 8, 3, 5]
SIDE = 0.25


def fitness(board):
    return 28 - sum(board[i] == board[j] or abs(board[i] - board[j]) == j - i for i in range(8) for j in range(i + 1, 8))


def evolve(seed, size=80):
    dice = random.Random(seed)
    crowd, best = [[dice.randint(1, 8) for _ in range(8)] for _ in range(size)], []
    while not best or best[-1] < 28:
        marks = [fitness(board) for board in crowd]
        best.append(max(marks))
        weights, fresh = [math.exp(mark / 1.5) for mark in marks], []
        for _ in range(size):
            a, b = dice.choices(crowd, weights, k=2)
            cut = dice.randint(1, 7)
            child = a[:cut] + b[cut:]
            if dice.random() < 0.3:
                child[dice.randrange(8)] = dice.randint(1, 8)
            fresh.append(child)
        crowd = fresh
    return best


class Room(Piece):
    def construct(self):
        title = words("Cruzar dos tableros", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        self.play(m.FadeIn(title), run_time=0.5)

        def grid(x, y):
            return m.VGroup(*[m.Square(side_length=SIDE, color=DIM, fill_color=DIM if (c + r) % 2 else "#14181D", fill_opacity=0.75, stroke_width=1).move_to(place(x, y, c, r)) for c in range(8) for r in range(1, 9)])

        def place(x, y, column, row):
            return [x + SIDE * (column - 3.5), y + SIDE * (row - 4.5), 0]

        def queens(board, x, y, shades):
            return [m.Dot(place(x, y, c, row), radius=0.095, color=shades[c]).set_z_index(3) for c, row in enumerate(board)]

        def genes(board, x, y, shades):
            return [tex(str(row), size=32, color=shades[c]).move_to([x + SIDE * (c - 3.5), y - 1.27, 0]) for c, row in enumerate(board)]

        spots = [(-5.3, 1.1), (-1.95, 1.1)]
        both = []
        for board, (x, y), color in zip((FIRST, SECOND), spots, (BLUE, ORANGE)):
            shapes = queens(board, x, y, [color] * 8), genes(board, x, y, [color] * 8)
            both.append(shapes)
            self.play(m.FadeIn(grid(x, y)), *[m.FadeIn(shape) for shape in shapes[0] + shapes[1]], run_time=0.7)
        code = words("cada número es la fila de una reina", size=28).move_to([3.8, 2.1, 0])
        rule = words("aptitud: 28 menos las parejas que se atacan", size=28, color=MUTED).move_to([3.8, 1.6, 0])
        self.play(m.FadeIn(code))
        self.play(m.FadeIn(rule), *[m.FadeIn(tex(str(fitness(board)), size=40, color=color).move_to([x + side, 1.1, 0])) for board, (x, _), color, side in ((FIRST, spots[0], BLUE, 1.38), (SECOND, spots[1], ORANGE, 1.38))])
        self.wait(0.7)
        cuts = [m.DashedLine([x, 2.25, 0], [x, -0.4, 0], color=RED, stroke_width=4).set_z_index(5) for x, _ in spots]
        join = words("se corta por la mitad y se cruzan", size=28, color=RED).move_to([3.8, 1.0, 0])
        self.play(*[m.Create(cut) for cut in cuts], m.FadeIn(join))
        x, y = -3.62, -1.65
        child, shades = FIRST[:4] + SECOND[4:], [BLUE] * 4 + [ORANGE] * 4
        balls, digits = queens(child, x, y, shades), genes(child, x, y, shades)
        self.play(m.FadeIn(grid(x, y)), run_time=0.4)
        self.play(*[m.TransformFromCopy(both[k // 4][0][k], balls[k]) for k in range(8)], *[m.TransformFromCopy(both[k // 4][1][k], digits[k]) for k in range(8)], run_time=1.3)
        mark = tex(str(fitness(child)), size=44, color=AMBER).move_to([x + 1.42, y, 0])
        self.play(m.FadeIn(mark))
        self.wait(0.6)
        better = child[:2] + [1] + child[3:]
        change = words("y a veces una reina muta", size=28, color=GREEN).move_to([3.8, 0.5, 0])
        fresh = tex("1", size=32, color=GREEN).move_to(digits[2].get_center())
        full = tex(str(fitness(better)), size=44, color=GREEN).move_to([x + 1.42, y, 0])
        self.play(m.FadeIn(change), balls[2].animate.move_to(place(x, y, 2, 1)).set_color(GREEN), m.FadeOut(digits[2]), m.FadeOut(mark), run_time=0.8)
        self.play(m.FadeIn(fresh), m.FadeIn(full), run_time=0.5)
        self.wait(0.6)
        best = evolve(1)
        low, high, left, wide = -2.75, -0.75, 1.5, 4.8

        def dot(turn, value):
            return [left + wide * turn / (len(best) - 1), low + (high - low) * (value - 23) / 5, 0]

        axes = m.VGroup(m.Line([left, low, 0], [left + wide, low, 0], color=MUTED, stroke_width=3), m.DashedLine([left, high, 0], [left + wide, high, 0], color=GREEN, stroke_width=3), tex("28", size=30, color=GREEN).move_to([left - 0.35, high, 0]), tex("23", size=30, color=MUTED).move_to([left - 0.35, low, 0]))
        crowd = words("la mejor de una población de 80 tableros:", size=28, color=MUTED).move_to([3.8, -0.2, 0])
        self.play(m.FadeIn(axes), m.FadeIn(crowd))
        corners = [dot(0, best[0])]
        for turn in range(1, len(best)):
            corners += [dot(turn, best[turn - 1]), dot(turn, best[turn])]
        self.play(m.Create(m.VMobject(color=AMBER, stroke_width=5).set_points_as_corners(corners)), run_time=2, rate_func=m.linear)
        done = words(f"generación {len(best) - 1}: aparece una solución", size=28, color=GREEN).move_to([3.8, -3.1, 0])
        self.play(m.FadeIn(done))
        self.wait(1.4)
        end = words("Dos soluciones a medias pueden dar una completa", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
