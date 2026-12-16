import heapq
from collections import deque
import manimgx as m
from style import Piece, blend, tex, words, MUTED, DIM, BLUE, DEEP, TEAL, GREEN, AMBER, ORANGE, RED, INK

MAP = ["K..#...", ".#.#.#.", ".#S+...", ".#.#.#.", "...#..G"]
SIDE, LEFT, TOP = 0.86, -6.5, 2.4
PLACES = {mark: (x, y) for y, row in enumerate(MAP) for x, mark in enumerate(row) if mark in "KSG+"}
KEY, START, GOAL, DOOR = (PLACES[mark] for mark in "KSG+")


def spot(cell):
    return [LEFT + SIDE * (cell[0] + 0.5), TOP - SIDE * (cell[1] + 0.5), 0]


def near(cell, opened=True):
    x, y = cell
    sides = [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
    return [(a, b) for a, b in sides if 0 <= a < 7 and 0 <= b < 5 and MAP[b][a] != "#" and (opened or (a, b) != DOOR)]


def steps(start):
    far, queue = {start: 0}, deque([start])
    while queue:
        cell = queue.popleft()
        for side in near(cell):
            if side not in far:
                far[side] = far[cell] + 1
                queue.append(side)
    return far


FAR = {cell: steps(cell) for y in range(5) for x in range(7) if MAP[y][x] != "#" for cell in [(x, y)]}


def relaxed(state):
    cell, key, opened = state
    if opened:
        return FAR[cell][GOAL]
    if key:
        return 1 + FAR[cell][GOAL]
    return 2 + min(FAR[hub][cell] + FAR[hub][KEY] + FAR[hub][GOAL] for hub in FAR)


def search(guess):
    start = (START, False, False)
    cost, parent, queue, done, turn = {start: 0}, {start: None}, [(guess(start), 0, 0, start)], set(), 0
    while queue:
        state = heapq.heappop(queue)[3]
        if state in done:
            continue
        done.add(state)
        cell, key, opened = state
        if cell == GOAL:
            path = []
            while state:
                path.append(state)
                state = parent[state]
            return path[::-1], len(done)
        moves = [(side, key, opened) for side in near(cell, opened)]
        moves += [(cell, True, opened)] if cell == KEY and not key else []
        moves += [(cell, key, True)] if key and not opened and DOOR in near(cell) else []
        for move in moves:
            if cost[state] + 1 < cost.get(move, 99):
                cost[move], parent[move], turn = cost[state] + 1, state, turn + 1
                heapq.heappush(queue, (cost[move] + guess(move), -cost[move], turn, move))


class Room(Piece):
    def construct(self):
        title = words("¿Cuánto falta? Se pregunta en un mundo más fácil", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        board = m.VGroup()
        for y, row in enumerate(MAP):
            for x, mark in enumerate(row):
                board.add(m.Square(side_length=SIDE, color=MUTED, fill_color="#8B949E" if mark == "#" else DIM, fill_opacity=0.55 if mark == "#" else 0.2, stroke_width=2).move_to(spot((x, y))))
        kx, ky, _ = spot(KEY)
        key = m.VGroup(m.Circle(radius=0.12, color=AMBER, stroke_width=5).move_to([kx - 0.14, ky, 0]), m.Line([kx - 0.02, ky, 0], [kx + 0.28, ky, 0], color=AMBER, stroke_width=5), m.Line([kx + 0.24, ky, 0], [kx + 0.24, ky - 0.12, 0], color=AMBER, stroke_width=5)).set_z_index(4)
        door = m.Rectangle(width=0.5, height=SIDE, color=ORANGE, fill_color=ORANGE, fill_opacity=0.7, stroke_width=3).move_to(spot(DOOR)).set_z_index(3)
        goal = words("meta", size=24, color=GREEN).move_to(spot(GOAL)).set_z_index(5)
        robot = m.Dot(spot(START), radius=0.2, color=BLUE).set_z_index(6)
        self.play(m.FadeIn(title), m.FadeIn(board), m.FadeIn(key), m.FadeIn(door), m.FadeIn(goal), m.FadeIn(robot))
        law = m.VGroup(words("al moverse, una acción hace dos cosas:", size=28).move_to([3.8, 2.1, 0]), m.VGroup(words("agrega En(aquí)", size=28, color=GREEN), words("borra En(allá)", size=28, color=RED)).arrange(m.RIGHT, buff=0.5).move_to([3.8, 1.6, 0]))
        self.play(m.FadeIn(law))
        self.wait(1)
        first = m.VGroup(words("idea 1: ignorar lo que la acción pide", size=28, color=AMBER).move_to([3.8, 0.9, 0]), words("salta directo a la meta: $h = 1$", size=28).move_to([3.8, 0.45, 0]))
        jump = m.DashedLine(spot(START), spot(GOAL), color=AMBER, stroke_width=5).set_z_index(5)
        self.play(m.FadeIn(first), m.FadeIn(jump))
        self.wait(1.1)
        second = m.VGroup(words("idea 2: ignorar lo que borra", size=28, color=GREEN).move_to([3.8, -0.2, 0]), words("queda en todas las casillas a la vez", size=28).move_to([3.8, -0.65, 0]))
        self.play(m.FadeOut(jump), m.FadeIn(second))
        level, reached, has, opened, inked = 0, {START: 0}, None, None, m.VGroup()
        count = words("paso $0$", size=32, color=GREEN).move_to([-3.5, -2.4, 0])
        self.play(m.FadeIn(count), run_time=0.3)
        while GOAL not in reached:
            level += 1
            fresh = {side for cell in reached for side in near(cell, opened is not None and opened < level) if side not in reached}
            took = has is None and KEY in reached
            turned = opened is None and has is not None and has < level
            reached.update({cell: level for cell in fresh})
            paint = m.VGroup()
            for cell in fresh:
                x, y, _ = spot(cell)
                paint.add(m.Square(side_length=SIDE * 0.94, color=GREEN, fill_color=blend((DEEP, TEAL, GREEN), min(level / 12, 1)), fill_opacity=0.55, stroke_width=0).move_to([x, y, 0]).set_z_index(1))
                if cell not in (KEY, GOAL):
                    paint.add(tex(str(level), size=28).move_to([x, y, 0]).set_z_index(5))
            tick = words(f"paso ${level}$", size=32, color=GREEN).move_to([-3.5, -2.4, 0])
            self.remove(count)
            self.add(tick)
            count = tick
            extra = []
            if took:
                has = level
                extra.append(key.animate.set_color(GREEN))
            if turned:
                opened = level
                extra.append(m.FadeOut(door))
            self.play(*([m.FadeIn(paint)] if fresh else []), *extra, run_time=0.35)
            inked.add(paint)
            self.wait(0.2)
        path, informed = search(relaxed)
        _, blind = search(lambda state: 0)
        found = words(f"la meta aparece en el paso {level}: $h = {level}$", size=28, color=GREEN).move_to([3.8, -1.1, 0])
        self.play(m.FadeIn(found))
        self.wait(1.2)
        self.play(m.FadeOut(inked), m.FadeOut(count), m.FadeIn(door), key.animate.set_color(AMBER), run_time=0.6)
        real = words(f"de verdad son {len(path) - 1}: hay que devolverse", size=28, color=BLUE).move_to([3.8, -1.75, 0])
        self.play(m.FadeIn(real), run_time=0.5)
        self.play(m.FadeOut(goal), run_time=0.3)
        for old, new in zip(path, path[1:]):
            if new[0] != old[0]:
                self.play(robot.animate.move_to(spot(new[0])), *([key.animate.move_to([spot(new[0])[0], spot(new[0])[1] + 0.02, 0])] if new[1] and not new[2] else []), run_time=0.17)
            elif new[2] != old[2]:
                self.play(m.FadeOut(door), m.FadeOut(key), run_time=0.3)
            else:
                self.wait(0.2)
        seen = m.VGroup(words("estados que hay que mirar:", size=28, color=MUTED).move_to([3.8, -2.4, 0]), words(f"a ciegas {blind}, con la idea 2 solo {informed}", size=28).move_to([3.8, -2.85, 0]))
        ends = m.VGroup(*[tex(str(reached[cell]), size=28).move_to(spot(cell)).set_z_index(5) for cell in (START, KEY)])
        self.play(m.FadeIn(seen), m.FadeIn(inked), m.FadeIn(ends))
        self.wait(1.4)
        end = words("Un problema más fácil dice cuánto falta, sin pasarse", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
