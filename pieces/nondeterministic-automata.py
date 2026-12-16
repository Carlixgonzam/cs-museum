import manimgx as m
from style import Piece, Machine, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

WORD = "abab"
LEFT, STEP = -5.5, 1.1
ROWS = {0: -0.95, 1: -1.8, 2: -2.65}


def spot(time, state):
    return [LEFT + STEP * time, ROWS[state], 0]


def link(time, before, after, color=MUTED, width=4):
    a, b = spot(time, before), spot(time + 1, after)
    reach = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5
    ux, uy = (b[0] - a[0]) / reach, (b[1] - a[1]) / reach
    return m.Line([a[0] + 0.15 * ux, a[1] + 0.15 * uy, 0], [b[0] - 0.15 * ux, b[1] - 0.15 * uy, 0], color=color, stroke_width=width)


class Room(Piece):
    def construct(self):
        title = words("Una palabra, varios caminos", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        machine = Machine({"0": (-5.5, 1.35), "1": (-3.6, 1.35), "2": (-1.7, 1.35)}, radius=0.4)
        parts = m.VGroup(machine.entry("0"), machine.loop("0", "a, b", size=30), machine.edge("0", "1", "a"), machine.edge("1", "2", "b"), machine.state("0"), machine.state("1"), machine.state("2", final=True))
        task = words("palabras que terminan en $ab$", size=30).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(parts), m.FadeIn(task))
        fork = words("en 0, con $a$, hay dos flechas", size=28, color=AMBER).move_to([3.8, 1.35, 0])
        gap = words("en 2 no sale ninguna", size=28, color=RED).move_to([3.8, 0.85, 0])
        self.play(m.FadeIn(fork))
        self.play(m.FadeIn(gap))
        self.wait(0.8)
        labels = m.VGroup(*[tex(str(state), size=34, color=MUTED).move_to([LEFT - 0.75, y, 0]) for state, y in ROWS.items()])
        letters = m.VGroup(*[tex(letter, size=40).move_to([LEFT + STEP * (k + 0.5), -0.4, 0]) for k, letter in enumerate(WORD)])
        dots = {(0, 0): m.Dot(spot(0, 0), radius=0.11, color=INK)}
        self.play(m.FadeIn(labels), m.FadeIn(letters), m.FadeIn(dots[(0, 0)]))
        lights = m.VGroup(machine.glow("0"))
        self.play(m.FadeIn(lights), run_time=0.4)
        alive = {0}
        for time, letter in enumerate(WORD):
            moves, reached = [], set()
            for state in sorted(alive):
                targets = {(0, "a"): [0, 1], (0, "b"): [0], (1, "b"): [2]}.get((state, letter), [])
                for target in targets:
                    reached.add(target)
                    moves.append(m.FadeIn(link(time, state, target)))
                if not targets:
                    x, y, _ = spot(time, state)
                    cross = m.VGroup(m.Line([x + 0.3, y - 0.12, 0], [x + 0.54, y + 0.12, 0], color=RED, stroke_width=5), m.Line([x + 0.3, y + 0.12, 0], [x + 0.54, y - 0.12, 0], color=RED, stroke_width=5))
                    moves.append(m.FadeIn(cross))
            for state in reached:
                dots[(time + 1, state)] = m.Dot(spot(time + 1, state), radius=0.11, color=INK)
                moves.append(m.FadeIn(dots[(time + 1, state)]))
            fresh = m.VGroup(*[machine.glow(str(state)) for state in sorted(reached)])
            self.play(letters[time].animate.set_color(AMBER), m.FadeOut(lights), m.FadeIn(fresh), *moves, run_time=0.9)
            lights, alive = fresh, reached
            self.wait(0.6)
            if time == 2:
                stop = words("el que ya estaba en 2 se queda sin flecha", size=28, color=RED).move_to([3.8, 0.1, 0])
                self.play(m.FadeIn(stop))
                self.wait(0.6)
        good = m.VGroup(*[link(time, before, after, GREEN, 8) for time, (before, after) in enumerate([(0, 0), (0, 0), (0, 1), (1, 2)])]).set_z_index(4)
        goal = m.Circle(radius=0.22, color=GREEN, stroke_width=5).move_to(spot(4, 2))
        self.play(m.LaggedStart(*[m.FadeIn(part) for part in good], lag_ratio=0.4), run_time=1.4)
        self.play(m.FadeIn(goal), run_time=0.4)
        yes = m.VGroup(tex("abab", size=44, color=GREEN).move_to([3.8, -0.75, 0]), words("un camino termina en 2: se acepta", size=28, color=GREEN).move_to([3.8, -1.25, 0]))
        self.play(m.FadeIn(yes))
        self.wait(0.8)
        no = m.VGroup(tex("aba", size=44, color=RED).move_to([3.8, -2.05, 0]), words("los caminos terminan en 0 y en 1: se rechaza", size=28, color=RED).move_to([3.8, -2.55, 0]))
        self.play(m.FadeIn(no))
        self.wait(1.2)
        end = words("Basta con que un camino llegue a un estado final", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
