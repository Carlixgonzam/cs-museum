import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, PURPLE, INK

WORLDS = [(RED, RED, BLUE, GREEN), (BLUE, RED, BLUE, GREEN), (GREEN, AMBER, RED, AMBER), (RED, GREEN, BLUE, AMBER)]
ROWS = [1.65, 0.45, -0.75, -1.95]
TABLE, CHAIR, CANS = -5.9, -4.35, (-2.6, -1.5)


def table(y, color):
    x = TABLE
    return m.VGroup(m.Rectangle(width=1.1, height=0.17, color=INK, fill_color=color, fill_opacity=1, stroke_width=2).move_to([x, y + 0.22, 0]), *[m.Rectangle(width=0.13, height=0.56, color=INK, fill_color=color, fill_opacity=1, stroke_width=2).move_to([x + side, y - 0.15, 0]) for side in (-0.42, 0.42)])


def chair(y, color):
    x = CHAIR
    return m.VGroup(m.Rectangle(width=0.13, height=0.95, color=INK, fill_color=color, fill_opacity=1, stroke_width=2).move_to([x - 0.26, y + 0.05, 0]), m.Rectangle(width=0.13, height=0.42, color=INK, fill_color=color, fill_opacity=1, stroke_width=2).move_to([x + 0.26, y - 0.22, 0]), m.Rectangle(width=0.65, height=0.15, color=INK, fill_color=color, fill_opacity=1, stroke_width=2).move_to([x, y + 0.02, 0]))


def can(k, y, color):
    x = CANS[k]
    return m.VGroup(m.Rectangle(width=0.55, height=0.6, color=MUTED, fill_color=DIM, fill_opacity=1, stroke_width=3).move_to([x, y - 0.08, 0]), m.Rectangle(width=0.55, height=0.17, color=INK, fill_color=color, fill_opacity=1, stroke_width=2).move_to([x, y + 0.2, 0]))


class Room(Piece):
    def construct(self):
        title = words("Planear sin saber qué va a pasar", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        heads = m.VGroup(*[words(text, size=24, color=MUTED).move_to([x, 2.5, 0]) for text, x in (("mesa", TABLE), ("silla", CHAIR), ("tarros", sum(CANS) / 2))])
        task = m.VGroup(words("la mesa y la silla deben quedar iguales,", size=28).move_to([3.8, 2.1, 0]), words("y no se sabe de qué color es nada", size=28).move_to([3.8, 1.65, 0]))

        def scene(hidden):
            return [{"table": table(y, DIM if hidden else world[0]), "chair": chair(y, DIM if hidden else world[1]), "cans": m.VGroup(can(0, y, DIM if hidden else world[2]), can(1, y, DIM if hidden else world[3]))} for y, world in zip(ROWS, WORLDS)]

        def whole(parts):
            return m.VGroup(*[part for row in parts for part in row.values()])

        blank = scene(True)
        four = words("cuatro casos posibles", size=26, color=MUTED).move_to([-3.7, -2.85, 0])
        self.play(m.FadeIn(title), m.FadeIn(heads), m.FadeIn(whole(blank)), m.FadeIn(task), m.FadeIn(four))
        self.wait(0.9)
        blind = words("sin mirar: todo con el primer tarro", size=28, color=AMBER).move_to([3.8, 0.95, 0])
        shown = scene(False)
        self.play(m.FadeIn(blind), m.FadeOut(whole(blank)), m.FadeIn(whole(shown)))
        self.wait(1)

        def coat(parts, jobs, time=0.7):
            fresh, old = [], []
            for k, piece, shade in jobs:
                new = (table if piece == "table" else chair)(ROWS[k], shade)
                old.append(parts[k][piece])
                fresh.append(new)
                parts[k][piece] = new
            self.play(*[m.FadeIn(new.set_z_index(2)) for new in fresh], run_time=time)
            self.remove(*old)

        def glow(jobs):
            return m.VGroup(*[m.RoundedRectangle(width=0.8, height=0.95, corner_radius=0.12, color=AMBER, stroke_width=5).move_to([CANS[which], ROWS[k], 0]) for k, which in jobs])

        rings = glow([(k, 0) for k in range(4)])
        self.play(m.FadeIn(rings), run_time=0.4)
        coat(shown, [(k, "table", WORLDS[k][2]) for k in range(4)])
        coat(shown, [(k, "chair", WORLDS[k][2]) for k in range(4)])
        ticks = m.VGroup(*[words("iguales", size=24, color=GREEN).move_to([-0.35, y, 0]) for y in ROWS])
        eight = words("sirve siempre, pero gasta 8 capas", size=28).move_to([3.8, 0.5, 0])
        self.play(m.FadeIn(ticks), m.FadeIn(eight))
        self.wait(1.2)
        fresh = scene(False)
        self.play(m.FadeOut(whole(shown)), m.FadeOut(ticks), m.FadeOut(rings), m.FadeIn(whole(fresh)), run_time=0.7)
        shown = fresh
        look = words("mirando: un plan con casos", size=28, color=BLUE).move_to([3.8, -0.15, 0])
        self.play(m.FadeIn(look), run_time=0.5)
        cases = [(0, [], [], "si ya son iguales, nada", 0), (1, [("chair", BLUE)], [0], "si un tarro es igual a uno de los dos,", 1), (2, [("table", AMBER)], [1], "se pinta el otro", 1), (3, [("table", BLUE), ("chair", BLUE)], [0], "si no, los dos con el mismo tarro", 2)]
        for k, jobs, which, text, used in cases:
            frame = m.RoundedRectangle(width=6.1, height=1.12, corner_radius=0.12, color=BLUE, stroke_width=3).move_to([-3.65, ROWS[k], 0])
            rings = glow([(k, one) for one in which])
            self.play(m.FadeIn(frame), *([m.FadeIn(rings)] if which else []), m.FadeIn(words(text, size=28).move_to([3.8, -0.6 - 0.42 * k, 0])), run_time=0.5)
            if jobs:
                coat(shown, [(k, piece, shade) for piece, shade in jobs], 0.5)
            note = words(("sin capas", "1 capa", "2 capas")[used], size=24, color=GREEN).move_to([-0.35 if used else -0.35, ROWS[k], 0])
            self.play(m.FadeIn(note), m.FadeOut(frame), *([m.FadeOut(rings)] if which else []), run_time=0.4)
            self.wait(0.35)
        total = words("en total, 4 capas", size=28, color=BLUE).move_to([3.8, -2.28, 0])
        self.play(m.FadeIn(total), run_time=0.5)
        self.wait(0.8)
        stain = m.Rectangle(width=0.36, height=0.17, color=GREEN, fill_color=GREEN, fill_opacity=1, stroke_width=0).move_to([TABLE + 0.2, ROWS[3] + 0.22, 0]).set_z_index(4)
        stain.set_color(RED)
        ring = m.Circle(radius=0.33, color=RED, stroke_width=5).move_to(stain.get_center()).set_z_index(5)
        spoiled = words("¿quedó una mancha? se vuelve a planear", size=28, color=RED).move_to([3.8, -2.9, 0])
        self.play(m.FadeIn(stain), m.FadeIn(ring), m.FadeIn(spoiled))
        self.wait(1)
        self.play(m.FadeOut(stain), m.FadeOut(ring), run_time=0.6)
        self.wait(0.8)
        end = words("Mirar antes de actuar, y mirar otra vez después", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
