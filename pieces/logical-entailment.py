from itertools import product
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

CELLS = [(1, 1), (2, 1), (3, 1), (1, 2), (2, 2)]
UNKNOWN = [(1, 2), (2, 2), (3, 1)]
WORLDS = [tuple(cell for cell, pit in zip(UNKNOWN, choice) if pit) for choice in product((0, 1), repeat=3)]


def breeze(world, cell):
    return any(abs(cell[0] - pit[0]) + abs(cell[1] - pit[1]) == 1 for pit in world)


def corner(center, side, cell):
    return [center[0] + side * (cell[0] - 2), center[1] + side * (cell[1] - 1.5), 0]


def draw(center, side, pits=(), color=MUTED, width=2):
    parts = m.VGroup(*[m.Square(side_length=side, color=color, fill_color=DIM, fill_opacity=0.35, stroke_width=width).move_to(corner(center, side, cell)) for cell in CELLS])
    for pit in pits:
        parts.add(m.Circle(radius=side * 0.3, color=INK, fill_color="#000000", fill_opacity=1, stroke_width=2).move_to(corner(center, side, pit)))
    return parts


class Room(Piece):
    def construct(self):
        title = words("La cueva del Wumpus: ¿dónde están los hoyos?", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        home, side = (-3.5, 1.25), 0.88
        cave = draw(home, side, width=3)
        marks = m.VGroup(*[words("?", size=38, color=MUTED).move_to(corner(home, side, cell)) for cell in UNKNOWN])
        self.play(m.FadeIn(title), m.FadeIn(cave), m.FadeIn(marks))
        agent = m.Dot(corner(home, side, (1, 1)), radius=0.16, color=AMBER).set_z_index(5)
        rule = words("junto a un hoyo se siente brisa", size=28).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(agent), m.FadeIn(rule))
        calm = words("en [1,1] no hay brisa", size=28, color=GREEN).move_to([3.8, 1.5, 0])
        self.play(m.FadeIn(calm), run_time=0.6)
        self.wait(0.5)
        self.play(agent.animate.move_to(corner(home, side, (2, 1))), run_time=0.7)
        windy = words("en [2,1] sí", size=28, color=BLUE).move_to([3.8, 1.05, 0])
        wind = words("brisa", size=24, color=BLUE).move_to(corner((home[0], home[1] - 0.3), side, (2, 1)))
        self.play(m.FadeIn(windy), m.FadeIn(wind), run_time=0.6)
        self.wait(0.5)

        spots = {world: (-6.0 + 1.68 * (k % 4), -0.75 - 1.2 * (k // 4)) for k, world in enumerate(WORLDS)}
        minis = {world: draw(spot, 0.46, world) for world, spot in spots.items()}
        eight = words("tres casillas sin ver: $2^3 = 8$ mundos posibles", size=28).move_to([3.8, 0.45, 0])
        self.play(m.FadeIn(eight), m.LaggedStart(*[m.FadeIn(mini) for mini in minis.values()], lag_ratio=0.12), run_time=1.5)
        self.wait(0.7)

        def drop(test, text, color, y):
            lost = [world for world in minis if not test(world)]
            self.play(m.FadeIn(words(text, size=28, color=color).move_to([3.8, y, 0])), run_time=0.5)
            self.play(*[minis.pop(world).animate.set_opacity(0.13) for world in lost], run_time=0.8)
            self.wait(0.6)

        drop(lambda world: not breeze(world, (1, 1)), "sin brisa en [1,1]: se van cuatro", GREEN, -0.05)
        drop(lambda world: breeze(world, (2, 1)), "con brisa en [2,1]: se va otro", BLUE, -0.5)
        frames = m.VGroup(*[m.Rectangle(width=1.54, height=1.06, color=AMBER, stroke_width=4).move_to([*spots[world], 0]) for world in minis])
        self.play(m.FadeIn(frames), run_time=0.6)

        def ask(text, cell, y):
            free = [world for world in minis if cell not in world]
            sure = len(free) == len(minis)
            color = GREEN if sure else RED
            row = m.VGroup(words(text, size=28, color=color).move_to([2.85, y, 0]), tex(r"KB \models \alpha" if sure else r"KB \not\models \alpha", size=34, color=color).move_to([5.75, y, 0]))
            self.play(m.FadeIn(row), run_time=0.6)
            self.wait(0.9)

        ask(r"[1,2] libre: en los 3", (1, 2), -1.15)
        ask(r"[2,2] libre: solo en 1", (2, 2), -1.65)
        safe = m.Square(side_length=side, color=GREEN, fill_color=GREEN, fill_opacity=0.35, stroke_width=4).move_to(corner(home, side, (1, 2)))
        self.play(m.FadeOut(marks[0]), m.FadeIn(safe), run_time=0.5)
        self.play(agent.animate.move_to(corner(home, side, (1, 1))), run_time=0.5)
        self.play(agent.animate.move_to(corner(home, side, (1, 2))), run_time=0.5)
        lost = [world for world in minis if breeze(world, (1, 2))]
        keep = [k for k, world in enumerate(minis) if world not in lost]
        more = words("va a [1,2] y tampoco hay brisa: queda uno", size=28, color=GREEN).move_to([3.8, -2.35, 0])
        self.play(m.FadeIn(more), *[minis[world].animate.set_opacity(0.13) for world in lost], *[m.FadeOut(frames[k]) for k in range(len(minis)) if k not in keep], run_time=0.8)
        hole = m.Circle(radius=side * 0.3, color=RED, fill_color="#000000", fill_opacity=1, stroke_width=5).move_to(corner(home, side, (3, 1)))
        found = words("el hoyo está en [3,1], y nadie lo ha visto", size=28, color=RED).move_to([3.8, -2.85, 0])
        self.play(m.FadeOut(marks[1]), m.FadeOut(marks[2]), m.FadeIn(hole), m.FadeIn(found))
        self.wait(1.4)
        end = words("Se sabe lo que es cierto en todos los mundos que quedan", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
