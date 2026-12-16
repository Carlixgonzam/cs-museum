import heapq
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

COLUMNS, ROWS, SIDE, LEFT = 20, 7, 0.31, -6.65
START, GOAL = (4, 3), (16, 3)
WALLS = {(10, row) for row in range(1, 6)} | {(8, 1), (9, 1), (8, 5), (9, 5)}


def search(informed):
    def guess(cell):
        return abs(cell[0] - GOAL[0]) + abs(cell[1] - GOAL[1]) if informed else 0

    queue, cost, parent, opened, turn = [(guess(START), 0, 0, START)], {START: 0}, {}, [], 0
    while queue:
        cell = heapq.heappop(queue)[-1]
        if cell in opened:
            continue
        opened.append(cell)
        if cell == GOAL:
            break
        for dx, dy in ((1, 0), (0, -1), (0, 1), (-1, 0)):
            near = (cell[0] + dx, cell[1] + dy)
            if 0 <= near[0] < COLUMNS and 0 <= near[1] < ROWS and near not in WALLS and cost[cell] + 1 < cost.get(near, 999):
                cost[near], parent[near], turn = cost[cell] + 1, cell, turn + 1
                heapq.heappush(queue, (cost[near] + guess(near), -cost[near], turn, near))
    path = [GOAL]
    while path[-1] != START:
        path.append(parent[path[-1]])
    return opened, path[::-1]


class Room(Piece):
    def construct(self):
        title = words("Buscar a ciegas y buscar con una pista", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        self.play(m.FadeIn(title), run_time=0.6)

        def board(top):
            def spot(cell):
                return [LEFT + SIDE * (cell[0] + 0.5), top - SIDE * (cell[1] + 0.5), 0]

            frame = m.Rectangle(width=SIDE * COLUMNS, height=SIDE * ROWS, color=MUTED, stroke_width=3).move_to([LEFT + SIDE * COLUMNS / 2, top - SIDE * ROWS / 2, 0])
            walls = [m.Square(side_length=SIDE, color=MUTED, fill_color=MUTED, fill_opacity=1, stroke_width=0).move_to(spot(cell)) for cell in WALLS]
            ends = [m.Dot(spot(START), radius=0.11, color=INK).set_z_index(5), m.Dot(spot(GOAL), radius=0.11, color=RED).set_z_index(5)]
            return spot, m.VGroup(frame, *walls), m.VGroup(*ends).set_z_index(5)

        formula = tex("f(n)", "=", "g(n)", "+", "h(n)", size=54).move_to([3.8, 2.1, 0])
        formula[2].set_color(BLUE)
        formula[4].set_color(ORANGE)
        notes = [words("$g$: lo que ya se recorrió", size=28, color=BLUE).move_to([3.8, 1.35, 0]), words("$h$: lo que falta, estimado sin paredes", size=28, color=ORANGE).move_to([3.8, 0.85, 0])]
        runs = [("costo uniforme: solo mira $g$", False, BLUE, 2.2, 0.05, 3.6), ("A*: mira $g + h$", True, ORANGE, -0.65, -0.5, 2.4)]
        trails = []
        for name, informed, color, top, level, pace in runs:
            spot, frame, ends = board(top)
            label = words(name, size=26, color=color).move_to([LEFT + SIDE * COLUMNS / 2, top + 0.25, 0])
            moves = [m.FadeIn(frame), m.FadeIn(ends), m.FadeIn(label)]
            if informed:
                moves += [m.FadeIn(formula), m.FadeIn(notes[1]), m.FadeIn(notes[0])]
            self.play(*moves, run_time=0.9)
            self.wait(0.9 if informed else 0.3)
            opened, path = search(informed)
            tiles = [m.Square(side_length=SIDE * 0.9, color=color, fill_color=color, fill_opacity=0.5, stroke_width=0).move_to(spot(cell)) for cell in opened]
            self.play(m.LaggedStart(*[m.FadeIn(tile) for tile in tiles], lag_ratio=0.5), run_time=pace)
            count = words(f"{'A*' if informed else 'costo uniforme'} abrió {len(opened)} casillas", size=30, color=color).move_to([3.8, level, 0])
            trail = m.VMobject(color=AMBER, stroke_width=6).set_points_as_corners([spot(cell) for cell in path]).set_z_index(4)
            self.play(m.FadeIn(count), m.Create(trail), run_time=1)
            trails.append(len(path) - 1)
            self.wait(0.5)
        same = words(f"y los dos encuentran un camino de {trails[1]} pasos", size=28, color=AMBER).move_to([3.8, -1.15, 0])
        self.play(m.FadeIn(same))
        self.wait(0.8)
        law = words("$h$ nunca pasa del costo real $h^*$", size=28, color=GREEN).move_to([3.8, -1.95, 0])
        rule = tex(r"h(n) \le h^*(n)", size=46, color=GREEN).move_to([3.8, -2.6, 0])
        self.play(m.FadeIn(law), m.FadeIn(rule))
        self.wait(1.3)
        end = words("Si la pista nunca exagera, el camino sigue siendo el mejor", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
