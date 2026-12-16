import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

SIDE, LEFT, LOW = 1.08, -5.66, -2.2
PITS = [(3, 1), (3, 3), (4, 4)]
CELLS = [(x, y) for y in range(1, 5) for x in range(1, 5)]


def spot(cell):
    return [LEFT + SIDE * (cell[0] - 0.5), LOW + SIDE * (cell[1] - 0.5), 0]


def near(cell):
    x, y = cell
    return [spot for spot in ((x, y + 1), (x - 1, y), (x + 1, y), (x, y - 1)) if spot in CELLS]


def square(cell, color, fill=0.35, width=3):
    return m.Square(side_length=SIDE * 0.96, color=color, fill_color=color, fill_opacity=fill, stroke_width=width).move_to(spot(cell))


def breeze(cell):
    x, y, _ = spot(cell)
    waves = m.VGroup()
    for k in (-1, 0, 1):
        points = [[x - 0.3 + 0.06 * i, y + 0.17 * k + 0.05 * (1 if (i // 2) % 2 else -1) * (i % 2), 0] for i in range(11)]
        waves.add(m.VMobject(color=BLUE, stroke_width=4).set_points_smoothly(points))
    return waves


class Room(Piece):
    def construct(self):
        title = words("Una regla para toda la cueva", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        board = m.VGroup(*[m.Square(side_length=SIDE, color=MUTED, fill_color=DIM, fill_opacity=0.25, stroke_width=2).move_to(spot(cell)) for cell in CELLS])
        pits = m.VGroup(*[m.Circle(radius=0.33, color=INK, fill_color="#000000", fill_opacity=1, stroke_width=4).move_to(spot(pit)) for pit in PITS])
        self.play(m.FadeIn(title), m.FadeIn(board), m.FadeIn(pits))
        old = words("con lógica proposicional, una por casilla:", size=28, color=MUTED).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(old), run_time=0.6)
        listed = m.VGroup()
        for k, cell in enumerate([(1, 1), (2, 1), (3, 1), (4, 1)]):
            sides = r" \lor ".join(f"H_{{{x},{y}}}" for x, y in sorted(near(cell)))
            listed.add(tex(rf"B_{{{cell[0]},{cell[1]}}} \Leftrightarrow {sides}", size=32).move_to([3.8, 1.55 - 0.45 * k, 0]))
        listed.add(words("y faltan doce", size=28, color=RED).move_to([3.8, -0.25, 0]))
        self.play(m.LaggedStart(*[m.FadeIn(row) for row in listed], lag_ratio=0.35), run_time=2)
        self.wait(1.1)
        self.play(m.FadeOut(listed), m.FadeOut(old))
        pieces = m.VGroup(words("objetos: las casillas, el Wumpus", size=28).move_to([3.8, 2.1, 0]), words("relaciones: Hoyo, Brisa, Adyacente", size=28).move_to([3.8, 1.65, 0]), words("funciones: Casa(Wumpus)", size=28).move_to([3.8, 1.2, 0]))
        self.play(m.LaggedStart(*[m.FadeIn(row) for row in pieces], lag_ratio=0.5), run_time=1.5)
        self.wait(0.6)
        law = m.VGroup(tex(r"\forall s \; \text{Brisa}(s) \Leftrightarrow", size=40, color=AMBER).move_to([3.8, 0.4, 0]), tex(r"\exists r \; \text{Adyacente}(r, s) \land \text{Hoyo}(r)", size=40, color=AMBER).move_to([3.8, -0.2, 0]))
        self.play(m.FadeIn(law))
        self.wait(1)

        def note(text, color):
            return words(text, size=28, color=color).move_to([3.8, -0.95, 0])

        shown = None
        for k, cell in enumerate(CELLS):
            slow = k < 3
            here = square(cell, AMBER, 0.15, 6)
            around = m.VGroup(*[square(side, RED if side in PITS else MUTED, 0.3) for side in near(cell)])
            windy = any(side in PITS for side in near(cell))
            fresh = note(f"$s = [{cell[0]},{cell[1]}]$: " + ("hay un hoyo al lado" if windy else "ningún hoyo al lado"), BLUE if windy else MUTED)
            if shown:
                self.remove(shown)
            self.add(fresh, here, around)
            shown = fresh
            self.wait(0.75 if slow else 0.22)
            if windy:
                self.add(breeze(cell).set_z_index(4))
            self.wait(0.35 if slow else 0.12)
            self.remove(here, around)
        self.remove(shown)
        self.wait(0.3)
        size = m.VGroup(words("en una cueva de 100 por 100:", size=28).move_to([3.8, -1.2, 0]), words(r"$10\,000$ reglas proposicionales", size=28, color=RED).move_to([3.8, -1.7, 0]), words("o esta misma, sin cambiarle nada", size=28, color=GREEN).move_to([3.8, -2.2, 0]))
        self.play(m.LaggedStart(*[m.FadeIn(row) for row in size], lag_ratio=0.5), run_time=1.6)
        self.wait(1.4)
        end = words("Con variables, una frase habla de todas las casillas", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
