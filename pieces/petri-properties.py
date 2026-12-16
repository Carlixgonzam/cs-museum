import manimgx as m
from style import Piece, Machine, bow, flight, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

LINES = {"1": -5.3, "2": -1.7}
PLACES = {"A": (-3.5, 1.35), "B": (-3.5, -0.25)}
BARS = {}
for side, column in LINES.items():
    for name, level in (("e", 2.15), ("m", 0.55), ("u", -1.05)):
        PLACES[name + side] = (column, level)
    for name, level in (("x", 1.35), ("y", -0.25), ("z", -1.85)):
        BARS[name + side] = (column, level)
TAKES = {"x1": ["e1", "A"], "y1": ["m1", "B"], "z1": ["u1"], "x2": ["e2", "B"], "y2": ["m2", "A"], "z2": ["u2"]}
GIVES = {"x1": ["m1"], "y1": ["u1"], "z1": ["e1", "A", "B"], "x2": ["m2"], "y2": ["u2"], "z2": ["e2", "A", "B"]}
RADIUS = 0.32


def spot(name):
    return [*(PLACES.get(name) or BARS[name]), 0]


def arc(a, b):
    bend = {("z1", "e1"): 0.42, ("z2", "e2"): -0.42}.get((a, b), 0.0)
    near, far = [RADIUS + 0.05 if name in PLACES else 0.16 for name in (a, b)]
    if name_is_wide(a, b):
        near, far = [0.5 if name in BARS else value for name, value in ((a, near), (b, far))]
    home = a in BARS and a[0] == "z" and b in "AB"
    return flight(bow(spot(a), spot(b), bend, near, far), DIM if home else MUTED, 3, 0.16)


def name_is_wide(a, b):
    return abs(spot(a)[0] - spot(b)[0]) > 1 and abs(spot(a)[1] - spot(b)[1]) < 1


class Room(Piece):
    def construct(self):
        title = words("Todas las marcas a las que se puede llegar", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        rings = [m.Circle(radius=RADIUS, color=AMBER if name in "AB" else INK, stroke_width=4).move_to(spot(name)) for name in PLACES]
        bars = [m.Rectangle(width=0.8, height=0.14, color=INK, fill_color=INK, fill_opacity=1, stroke_width=0).move_to(spot(name)) for name in BARS]
        arcs = [arc(place, bar) for bar, places in TAKES.items() for place in places] + [arc(bar, place) for bar, places in GIVES.items() for place in places]
        names = m.VGroup(tex("A", size=32, color=AMBER).move_to([-3.5, 1.9, 0]), tex("B", size=32, color=AMBER).move_to([-3.5, -0.8, 0]))
        need = words("cada proceso necesita las dos llaves", size=28, color=MUTED).move_to([-3.5, -2.45, 0])
        order = words("uno toma primero $A$, y el otro, $B$", size=28, color=MUTED).move_to([-3.5, -2.95, 0])
        self.play(m.FadeIn(title), *[m.FadeIn(part) for part in (*rings, *bars, *arcs)], m.FadeIn(names), m.FadeIn(need), m.FadeIn(order))
        hue = {"1": BLUE, "2": ORANGE}

        def dot(name, at=None, color=None):
            return m.Dot(spot(at or name), radius=0.13, color=color or (AMBER if name in "AB" else hue[name[1]])).set_z_index(5)

        tokens = {name: dot(name) for name in ("e1", "e2", "A", "B")}
        self.play(*[m.FadeIn(token) for token in tokens.values()])
        graph = Machine({"00": (3.8, 1.75), "10": (2.6, 0.55), "01": (5.0, 0.55), "20": (1.4, 1.75), "02": (6.2, 1.75), "11": (3.8, -0.65)}, radius=0.38)
        count = words("llaves que tiene cada uno", size=28, color=MUTED).move_to([3.8, 2.5, 0])
        self.play(m.FadeIn(count), m.FadeIn(graph.state("00", size=32)))
        glow = graph.glow("00")
        self.play(m.FadeIn(glow), run_time=0.4)
        seen, drawn = {"00"}, set()

        def fire(bar, before, after, pace=0.6):
            gone = [tokens.pop(name) for name in TAKES[bar]]
            self.play(*[token.animate.move_to(spot(bar)) for token in gone], run_time=pace)
            self.remove(*gone)
            fresh = {name: dot(name, bar) for name in GIVES[bar]}
            self.add(*fresh.values())
            moves = [token.animate.move_to(spot(name)) for name, token in fresh.items()]
            tokens.update(fresh)
            if after not in seen:
                seen.add(after)
                moves.append(m.FadeIn(graph.state(after, size=32, color=RED if after == "11" else INK)))
            if (before, after) not in drawn:
                drawn.add((before, after))
                moves.append(m.FadeIn(graph.edge(before, after)))
            self.play(*moves, glow.animate.move_to(graph.at(after)), run_time=pace)
            self.wait(0.2)

        self.wait(0.4)
        fire("x1", "00", "10", 0.8)
        fire("y1", "10", "20", 0.8)
        fire("z1", "20", "00")
        fire("x2", "00", "01", 0.5)
        fire("y2", "01", "02", 0.5)
        fire("z2", "02", "00", 0.5)
        fire("x1", "00", "10", 0.5)
        fire("x2", "10", "11", 0.8)
        self.play(m.FadeIn(graph.edge("01", "11")), glow.animate.set_color(RED))
        crosses = m.VGroup(*[m.Rectangle(width=1.0, height=0.34, color=RED, stroke_width=4).move_to(spot(name)) for name in ("y1", "y2")])
        dead = words("en 11 nada puede disparar: hay bloqueo", size=28, color=RED).move_to([3.8, -1.45, 0])
        self.play(m.FadeIn(crosses), m.FadeIn(dead))
        self.wait(1)
        reach = words("son 6 marcas: a 22 no se llega nunca", size=28, color=GREEN).move_to([3.8, -1.95, 0])
        bound = words("ningún lugar pasa de una ficha: es acotada", size=28, color=BLUE).move_to([3.8, -2.45, 0])
        same = words("cada llave está libre o la tiene uno: invariante", size=28, color=AMBER).move_to([3.8, -2.95, 0])
        for line in (reach, bound, same):
            self.play(m.FadeIn(line))
            self.wait(0.5)
        self.wait(0.9)
        end = words("El mapa de marcas muestra el bloqueo antes de que ocurra", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
