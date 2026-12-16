import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

SIDE, LEFT, TOP = 1.38, -6.3, 2.35
EXITS = {(3, 0): 1.0, (3, 1): -1.0}
WALL = (1, 1)
CELLS = [(x, y) for y in range(3) for x in range(4) if (x, y) != WALL]
TURNS = {(0, -1): [(-1, 0), (1, 0)], (0, 1): [(-1, 0), (1, 0)], (1, 0): [(0, -1), (0, 1)], (-1, 0): [(0, -1), (0, 1)]}


def land(cell, move):
    near = (cell[0] + move[0], cell[1] + move[1])
    return near if near in CELLS else cell


def worth(values, cell, move):
    return 0.9 * sum(odds * values[land(cell, way)] for odds, way in ((0.8, move), (0.1, TURNS[move][0]), (0.1, TURNS[move][1])))


def sweep(values):
    return {cell: EXITS[cell] if cell in EXITS else max(worth(values, cell, move) for move in TURNS) for cell in CELLS}


def spot(cell):
    return [LEFT + SIDE * (cell[0] + 0.5), TOP - SIDE * (cell[1] + 0.5), 0]


class Room(Piece):
    def construct(self):
        title = words("El valor de cada casilla", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        rule = m.VGroup(tex(r"V_{k+1}(s) = \max_a \sum_{s'} T(s, a, s')", size=36).move_to([3.8, 2.05, 0]), tex(r"\left[ R(s, a, s') + \gamma V_k(s') \right]", size=36).move_to([4.5, 1.3, 0]))
        wall = m.Square(side_length=SIDE, color=MUTED, fill_color=DIM, fill_opacity=1, stroke_width=3).move_to(spot(WALL))

        def board(values):
            group = m.VGroup()
            for cell in CELLS:
                value = values[cell]
                color = GREEN if value >= 0 else RED
                group.add(m.Square(side_length=SIDE, color=MUTED, fill_color=color, fill_opacity=min(abs(value), 1) * 0.65, stroke_width=3).move_to(spot(cell)), tex(f"{value:.2f}", size=36).move_to(spot(cell)))
            return group

        values = {cell: 0.0 for cell in CELLS}
        shown = board(values)
        count = tex("k = 0", size=44, color=AMBER).move_to([-3.5, -2.2, 0])
        self.play(m.FadeIn(title), m.FadeIn(shown), m.FadeIn(wall), m.FadeIn(count), m.FadeIn(rule))
        noise = words(r"80\% va adonde quiere, 10\% a cada lado", size=28, color=MUTED).move_to([3.8, 0.5, 0])
        fade = words("$\\gamma = 0.9$: lo que tarda vale menos", size=28, color=MUTED).move_to([3.8, 0.0, 0])
        self.play(m.FadeIn(noise))
        self.play(m.FadeIn(fade))
        self.wait(0.6)
        step, comments = 0, {1: ("al comienzo solo valen las salidas", AMBER, -0.85), 2: ("$0.9 \\cdot 0.8 \\cdot 1 = 0.72$ al lado de la meta", GREEN, -1.35), 5: ("cada vuelta llega una casilla más lejos", BLUE, -1.85)}
        for goal in (1, 2, 3, 4, 5, 7, 10, 100):
            while step < goal:
                values, step = sweep(values), step + 1
            fresh = board(values)
            tick = tex(f"k = {step}", size=44, color=AMBER).move_to([-3.5, -2.2, 0])
            extra = []
            if goal in comments:
                text, color, y = comments[goal]
                extra.append(m.FadeIn(words(text, size=28, color=color).move_to([3.8, y, 0])))
            self.remove(count)
            self.add(tick)
            count = tick
            self.play(m.FadeIn(fresh), *extra, run_time=0.6)
            self.remove(shown)
            shown = fresh
            self.wait(0.9 if goal in comments else 0.35)
        arrows = m.VGroup()
        for cell in CELLS:
            if cell in EXITS:
                continue
            dx, dy = max(TURNS, key=lambda move: worth(values, cell, move))
            x, y, _ = spot(cell)
            ux, uy = dx, -dy
            tip, base = [x + 0.64 * ux, y + 0.64 * uy, 0], [x + 0.46 * ux, y + 0.46 * uy, 0]
            arrows.add(m.Polygon(tip, [base[0] - 0.17 * uy, base[1] + 0.17 * ux, 0], [base[0] + 0.17 * uy, base[1] - 0.17 * ux, 0], color=AMBER, fill_color=AMBER, fill_opacity=1, stroke_width=0).set_z_index(5))
        policy = words("la política: ir hacia donde más vale", size=28, color=AMBER).move_to([3.8, -2.35, 0])
        self.play(m.LaggedStart(*[m.FadeIn(arrow) for arrow in arrows], lag_ratio=0.1), m.FadeIn(policy), run_time=1.2)
        shy = words("junto al $-1$ prefiere dar la vuelta", size=28, color=RED).move_to([3.8, -2.85, 0])
        self.play(m.FadeIn(shy))
        self.wait(1.4)
        end = words("El valor de la meta se riega hasta la última casilla", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
