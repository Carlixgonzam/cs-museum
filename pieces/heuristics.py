import heapq
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

START, GOAL = (7, 2, 4, 5, 0, 6, 8, 3, 1), (1, 2, 3, 4, 5, 6, 7, 8, 0)
SIDE, CENTER = 1.15, (-4.35, 0.15)


def far(tile, place):
    return abs(place % 3 - (tile - 1) % 3) + abs(place // 3 - (tile - 1) // 3)


def misplaced(board):
    return sum(tile and tile != GOAL[k] for k, tile in enumerate(board))


def distances(board):
    return sum(far(tile, k) for k, tile in enumerate(board) if tile)


def moves(board):
    hole = board.index(0)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        x, y = hole % 3 + dx, hole // 3 + dy
        if 0 <= x < 3 and 0 <= y < 3:
            near = list(board)
            near[hole], near[3 * y + x] = near[3 * y + x], 0
            yield tuple(near)


def search(guess):
    queue, cost, parent, opened = [(guess(START), 0, START)], {START: 0}, {}, set()
    while True:
        board = heapq.heappop(queue)[-1]
        if board in opened:
            continue
        opened.add(board)
        if board == GOAL:
            break
        for near in moves(board):
            if cost[board] + 1 < cost.get(near, 999):
                cost[near], parent[near] = cost[board] + 1, board
                heapq.heappush(queue, (cost[near] + guess(near), -cost[near], near))
    path = [GOAL]
    while path[-1] != START:
        path.append(parent[path[-1]])
    return len(opened), path[::-1]


def spot(place, center=CENTER, side=SIDE):
    return [center[0] + side * (place % 3 - 1), center[1] - side * (place // 3 - 1), 0]


class Room(Piece):
    def construct(self):
        title = words("Adivinar cuánto falta", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        frame = m.Square(side_length=3 * SIDE + 0.12, color=MUTED, stroke_width=5).move_to([*CENTER, 0])
        tiles = {tile: m.VGroup(m.Square(side_length=SIDE * 0.94, color=MUTED, fill_color=DIM, fill_opacity=0.8, stroke_width=3), tex(str(tile), size=52)).move_to(spot(k)) for k, tile in enumerate(START) if tile}
        small = m.VGroup(m.Square(side_length=1.35, color=GREEN, stroke_width=3).move_to([-1.15, 0.15, 0]), *[tex(str(tile), size=28, color=GREEN).move_to(spot(k, (-1.15, 0.15), 0.42)) for k, tile in enumerate(GOAL) if tile])
        aim = words("meta", size=28, color=GREEN).move_to([-1.15, 1.1, 0])
        ask = words("¿cuántos movimientos faltan, por lo menos?", size=28).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(frame), *[m.FadeIn(tile) for tile in tiles.values()], m.FadeIn(small), m.FadeIn(aim), m.FadeIn(ask))
        self.wait(0.6)
        wrong = [tile for k, tile in enumerate(START) if tile and tile != GOAL[k]]
        one = m.VGroup(words("$h_1$: las fichas que están fuera de lugar", size=28, color=ORANGE).move_to([3.8, 1.45, 0]), tex(f"h_1 = {misplaced(START)}", size=42, color=ORANGE).move_to([3.8, 0.9, 0]))
        self.play(*[tiles[tile][0].animate.set_color(ORANGE) for tile in wrong], m.FadeIn(one))
        self.wait(0.9)
        self.play(*[tiles[tile][0].animate.set_color(MUTED).set_fill(DIM, opacity=0.8) for tile in wrong], run_time=0.4)
        two = words("$h_2$: lo que le falta a cada ficha, sin estorbos", size=28, color=BLUE).move_to([3.8, 0.25, 0])
        self.play(m.FadeIn(two))
        steps = []
        for tile in wrong:
            place = START.index(tile)
            x, y, _ = spot(place)
            steps.append(tex(str(far(tile, place)), size=32, color=AMBER).move_to([x + 0.35, y + 0.33, 0]).set_z_index(5))
        self.play(m.LaggedStart(*[m.FadeIn(step) for step in steps], lag_ratio=0.4), run_time=1.6)
        total = tex(f"h_2 = {' + '.join(str(far(tile, START.index(tile))) for tile in wrong)} = {distances(START)}", size=38, color=BLUE).move_to([3.8, -0.3, 0])
        self.play(m.FadeIn(total))
        self.wait(0.9)
        self.play(*[m.FadeOut(step) for step in steps], run_time=0.4)
        blind, path = search(lambda board: 0)
        first, second = search(misplaced)[0], search(distances)[0]
        shown = None
        for k, (before, after) in enumerate(zip(path, path[1:])):
            tile = before[after.index(0)]
            self.play(tiles[tile].animate.move_to(spot(after.index(tile))), run_time=0.17)
            fresh = words(f"movimientos: {k + 1}", size=32, color=GREEN).move_to([CENTER[0], -2.15, 0])
            if shown:
                self.remove(shown)
            self.add(fresh)
            shown = fresh
        order = tex(rf"h_1 \le h_2 \le h^* = {len(path) - 1}", size=42, color=GREEN).move_to([3.8, -1.0, 0])
        self.play(m.FadeIn(order))
        self.wait(0.8)
        head = words("tableros que abre A* para resolverlo:", size=28, color=MUTED).move_to([3.8, -1.65, 0])
        self.play(m.FadeIn(head))
        for x, name, number, color in ((1.9, "h = 0", blind, MUTED), (3.95, "h_1", first, ORANGE), (5.7, "h_2", second, BLUE)):
            shape = m.VGroup(tex(name, size=34, color=color).move_to([x, -2.2, 0]), tex(f"{number:,}".replace(",", r"\,"), size=38, color=color).move_to([x, -2.7, 0]))
            self.play(m.FadeIn(shape), run_time=0.5)
        self.wait(1.5)
        end = words("Entre más cerca de la verdad, menos hay que buscar", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
