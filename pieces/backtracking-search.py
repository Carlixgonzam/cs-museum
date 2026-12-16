import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

LAND = {
    "WA": [(0, 6), (0.4, 3.2), (0.9, 2), (2.2, 2.3), (3.9, 3), (3.9, 8), (3.2, 8.3), (2.5, 7.6), (1.6, 6.8)],
    "NT": [(3.9, 5.2), (6.1, 5.2), (6.1, 8), (5.6, 8.3), (5.7, 9), (4.6, 8.9), (3.9, 8)],
    "SA": [(3.9, 5.2), (3.9, 3), (5, 3.2), (5.6, 2.4), (6, 2.9), (6.7, 1.5), (6.7, 5.2)],
    "Q": [(6.1, 5.2), (6.7, 5.2), (6.7, 4.4), (10, 4.4), (9.9, 5.4), (9, 6.6), (8.3, 7.4), (7.8, 9.4), (7.3, 8), (6.6, 7.7), (6.1, 8)],
    "NSW": [(6.7, 4.4), (10, 4.4), (9.6, 3.2), (9.1, 2), (8.2, 2.5), (6.7, 3)],
    "V": [(6.7, 3), (8.2, 2.5), (9.1, 2), (8, 1.4), (7.3, 1.6), (6.7, 1.5)],
    "T": [(7.5, 0.75), (8.8, 0.75), (8.5, -0.3), (7.9, -0.3)],
}
CENTERS = {"WA": (2.1, 5), "NT": (5, 6.8), "SA": (5.3, 4.2), "Q": (7.8, 6), "NSW": (8.2, 3.5), "V": (7.5, 2.15), "T": (8.15, 0.3)}
NEAR = {"WA": ["NT", "SA"], "NT": ["WA", "SA", "Q"], "SA": ["WA", "NT", "Q", "NSW", "V"], "Q": ["NT", "SA", "NSW"], "NSW": ["Q", "SA", "V"], "V": ["SA", "NSW"], "T": []}
PAINT = {"rojo": RED, "verde": GREEN, "azul": BLUE}
POOR = ["WA", "NSW", "T", "NT", "Q", "SA", "V"]


def place(x, y):
    return [-6.0 + 0.5 * x, -2.35 + 0.5 * y, 0]


def free(done, name):
    return [shade for shade in PAINT if all(done.get(near) != shade for near in NEAR[name])]


def search(order=None):
    done, log = {}, []

    def go():
        if len(done) == len(NEAR):
            return True
        name = order[len(done)] if order else min((n for n in NEAR if n not in done), key=lambda n: (len(free(done, n)), -len(NEAR[n])))
        for shade in free(done, name):
            done[name] = shade
            log.append(dict(done))
            if go():
                return True
            del done[name]
            log.append(dict(done))
        return False

    go()
    return log


class Room(Piece):
    def construct(self):
        title = words("Probar, chocar y devolverse", size=36, color=MUTED).to_edge(m.UP, buff=0.5)

        def atlas(done, counts=False):
            shapes = m.VGroup()
            for name, edge in LAND.items():
                color = PAINT[done[name]] if name in done else DIM
                shapes.add(m.Polygon(*[place(x, y) for x, y in edge], color=INK, fill_color=color, fill_opacity=0.75 if name in done else 0.35, stroke_width=2.5))
            for name, (x, y) in CENTERS.items():
                small = name in ("V", "T")
                if counts and name not in done:
                    shapes.add(tex(str(len(free(done, name))), size=30 if small else 44, color=AMBER).move_to(place(x, y)))
                else:
                    shapes.add(words(name, size=22 if small else 28).move_to(place(x, y)))
            return shapes

        shown = atlas({})
        rule = words("tres colores, y dos vecinas nunca iguales", size=28).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(shown), m.FadeIn(rule))
        self.wait(0.6)
        ideas = m.VGroup(words("se colorea una región a la vez", size=28, color=GREEN).move_to([3.8, 1.5, 0]), words("si ya no queda color, se borra la anterior", size=28, color=GREEN).move_to([3.8, 1.05, 0]))
        self.play(m.FadeIn(ideas))
        self.wait(0.6)
        order = words("en el orden " + ", ".join(POOR), size=26, color=MUTED).move_to([3.8, 0.4, 0])
        self.play(m.FadeIn(order))

        def tally(tries, undone, y):
            return m.VGroup(words(f"pintadas: ${tries}$", size=30).move_to([2.6, y, 0]), words(f"borradas: ${undone}$", size=30, color=RED if undone else INK).move_to([5.0, y, 0]))

        tries = undone = size = 0
        score = tally(0, 0, -0.1)
        self.play(m.FadeIn(score), run_time=0.4)
        for done in search(POOR):
            if len(done) > size:
                tries += 1
            else:
                undone += 1
            fresh, marks = atlas(done), tally(tries, undone, -0.1)
            self.remove(shown, score)
            self.add(fresh, marks)
            shown, score = fresh, marks
            self.wait(0.42 if tries + undone <= 8 else 0.2)
            size = len(done)
        waste = words("perdió tiempo con Tasmania, que no toca nada", size=28, color=RED).move_to([3.8, -0.6, 0])
        self.play(m.FadeIn(waste))
        self.wait(1.2)
        blank = atlas({}, True)
        better = m.VGroup(words("mejor: la región con menos colores posibles", size=28, color=AMBER).move_to([3.8, -1.35, 0]), words("y, si empatan, la de más vecinas", size=28, color=AMBER).move_to([3.8, -1.8, 0]))
        self.play(m.FadeOut(shown), m.FadeIn(blank), m.FadeIn(better), run_time=0.8)
        shown = blank
        score = tally(0, 0, -2.4)
        self.play(m.FadeIn(score), run_time=0.4)
        self.wait(0.4)
        for tries, done in enumerate(search(), 1):
            fresh, marks = atlas(done, True), tally(tries, 0, -2.4)
            self.remove(shown, score)
            self.add(fresh, marks)
            shown, score = fresh, marks
            self.wait(0.65)
        self.wait(1)
        end = words("Escoger bien por dónde empezar ahorra devolverse", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
