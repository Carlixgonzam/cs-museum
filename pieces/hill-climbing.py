import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

SIDE, LEFT, FLOOR = 0.56, -5.95, -2.45
START = (6, 3, 8, 5, 5, 2, 1, 4)
CLIMB = [(4, 2), (6, 8), (3, 6)]


def clashes(board):
    return [(i, j) for i in range(8) for j in range(i + 1, 8) if board[i] == board[j] or abs(board[i] - board[j]) == j - i]


def moved(board, column, row):
    return board[:column - 1] + (row,) + board[column:]


def neighbours(board):
    return {(c, r): moved(board, c, r) for c in range(1, 9) for r in range(1, 9) if r != board[c - 1]}


def sideways(board):
    level, layer, parent = len(clashes(board)), [board], {board: None}
    while True:
        fresh = []
        for here in layer:
            for near in neighbours(here).values():
                count = len(clashes(near))
                if count <= level and near not in parent:
                    parent[near] = here
                    fresh.append(near)
                    if count == 0:
                        path = [near]
                        while parent[path[-1]]:
                            path.append(parent[path[-1]])
                        return path[::-1]
        layer = fresh


def spot(column, row):
    return [LEFT + SIDE * (column - 0.5), FLOOR + SIDE * (row - 0.5), 0]


class Room(Piece):
    def construct(self):
        title = words("Ocho reinas que no se ataquen", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        cells = m.VGroup(*[m.Square(side_length=SIDE, color=DIM, fill_color=DIM if (c + r) % 2 else "#14181D", fill_opacity=0.75, stroke_width=1).move_to(spot(c, r)) for c in range(1, 9) for r in range(1, 9)])
        queens = [m.VGroup(m.Circle(radius=0.2, color=AMBER, fill_color=AMBER, fill_opacity=1, stroke_width=0), tex("Q", size=24, color="#000000")).move_to(spot(k + 1, row)).set_z_index(4) for k, row in enumerate(START)]
        self.play(m.FadeIn(title), m.FadeIn(cells), *[m.FadeIn(queen) for queen in queens])

        def attacks(board):
            return m.VGroup(*[m.Line(spot(i + 1, board[i]), spot(j + 1, board[j]), color=RED, stroke_width=4) for i, j in clashes(board)]).set_z_index(3)

        def scores(board):
            group, around = m.VGroup(), {place: len(clashes(near)) for place, near in neighbours(board).items()}
            least = min(around.values())
            for place, count in around.items():
                good = count == least and count < len(clashes(board))
                group.add(tex(str(count), size=26, color=GREEN if good else MUTED).move_to(spot(*place)))
            return group

        board = START
        lines = attacks(board)
        rule = words("$h$: cuántas parejas de reinas se atacan", size=28, color=RED).move_to([3.8, 2.1, 0])
        level = tex(f"h = {len(clashes(board))}", size=50, color=RED).move_to([3.8, 1.45, 0])
        self.play(m.FadeIn(lines), m.FadeIn(rule), m.FadeIn(level))
        self.wait(0.7)
        around = scores(board)
        look = words("en cada casilla, el $h$ que quedaría", size=28).move_to([3.8, 0.75, 0])
        pick = words("se mueve a donde más baja", size=28, color=GREEN).move_to([3.8, 0.3, 0])
        self.play(m.FadeIn(around), m.FadeIn(look))
        self.wait(0.5)
        self.play(m.FadeIn(pick))
        self.wait(0.5)

        def go(near, numbers=True, pace=0.7):
            nonlocal board, lines, level, around
            column = next(k for k in range(8) if near[k] != board[k])
            self.remove(around, lines)
            self.play(queens[column].animate.move_to(spot(column + 1, near[column])), run_time=pace)
            board = near
            count = len(clashes(board))
            lines, around = attacks(board), scores(board) if numbers else m.VGroup()
            self.remove(level)
            level = tex(f"h = {count}", size=50, color=RED if count else GREEN).move_to([3.8, 1.45, 0])
            self.add(lines, around, level)

        for place in CLIMB:
            go(moved(board, *place))
            self.wait(1)
        stuck = m.VGroup(words("todos los vecinos son iguales o peores:", size=28, color=ORANGE).move_to([3.8, -0.4, 0]), words("se quedó atascada en $h = 1$", size=28, color=ORANGE).move_to([3.8, -0.85, 0]))
        self.play(m.FadeIn(stuck))
        self.wait(1)
        idea = words("si se permiten empates, a veces sale:", size=28, color=BLUE).move_to([3.8, -1.5, 0])
        self.play(m.FadeIn(idea))
        for near in sideways(board)[1:]:
            go(near, False, 0.6)
            self.wait(0.3)
        self.play(*[queen[0].animate.set_color(GREEN).set_fill(GREEN, opacity=1) for queen in queens], run_time=0.5)
        rates = m.VGroup(words("desde un tablero al azar llega el 14\\%", size=28).move_to([3.8, -2.2, 0]), words("y con empates, el 94\\%", size=28).move_to([3.8, -2.65, 0]))
        self.play(m.FadeIn(rates))
        self.wait(1.4)
        end = words("Mirar solo a los vecinos es rápido, pero se atasca", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
