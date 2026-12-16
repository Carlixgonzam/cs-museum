import math
import manimgx as m
from style import Piece, blend, tex, words, MUTED, DIM, DEEP, BLUE, TEAL, GREEN, AMBER, RED

LEFT, LOW = -6.4, -2.8
WIDE, TALL = 0.72, 0.88
RATE, ROOM = 0.9, 4.0


def at(t, p):
    return [LEFT + WIDE * t, LOW + TALL * p, 0]


def slope(p):
    return RATE * p * (1 - p / ROOM)


def grown(start):
    return lambda t: ROOM / (1 + (ROOM / start - 1) * math.exp(-RATE * t))


class Room(Piece):
    def construct(self):
        title = words("Crecer hasta donde alcanza la comida", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(at(0, 0), at(8.1, 0), color=MUTED, stroke_width=2), m.Line(at(0, 0), at(0, 5.9), color=MUTED, stroke_width=2),
                        tex("t", size=34, color=MUTED).move_to(at(8.35, 0)), tex("P", size=34, color=MUTED).move_to(at(-0.45, 5.8)))
        free = tex("P' = kP", size=46, color=RED).move_to([3.8, 2.1, 0])
        early = words("sin límite, crece cada vez más rápido", size=28, color=RED).move_to([3.8, 1.5, 0])
        low = 0.4
        limit = math.log(5.8 / low) / RATE
        wild = m.DashedVMobject(m.VMobject(color=RED, stroke_width=5).set_points_as_corners([at(limit * k / 60, low * math.exp(RATE * limit * k / 60)) for k in range(61)]),
                                num_dashes=34).set_z_index(3)
        self.play(m.FadeIn(title), m.FadeIn(axes))
        self.play(m.FadeIn(free), m.FadeIn(early))
        self.play(m.Create(wild), run_time=2)
        rule = tex(r"P' = kP\left(1 - \frac{P}{K}\right)", size=46, color=GREEN).move_to([3.8, 0.4, 0])
        late = words("con un límite $K$, se va frenando", size=28, color=GREEN).move_to([3.8, -0.45, 0])
        top = m.DashedLine(at(0, ROOM), at(8.1, ROOM), color=AMBER, stroke_width=3)
        name = tex("K", size=38, color=AMBER).move_to(at(8.4, ROOM))
        self.play(m.FadeIn(rule), m.FadeIn(late), m.FadeIn(top), m.FadeIn(name))
        marks = m.VGroup()
        for i in range(17):
            for j in [*range(1, 10), *range(11, 15)]:
                t, p = 0.25 + i * 0.48, j * 0.4
                across, up = WIDE, TALL * slope(p)
                size = math.hypot(across, up)
                dx, dy = 0.13 * across / size, 0.13 * up / size
                here = at(t, p)
                share = min(abs(slope(p)) / (RATE * ROOM / 4), 1)
                marks.add(m.Line([here[0] - dx, here[1] - dy, 0], [here[0] + dx, here[1] + dy, 0], color=blend((DIM, DEEP, TEAL), share), stroke_width=3))
        self.play(m.FadeIn(marks))
        self.wait(0.6)
        paths = []
        for start, color in ((low, GREEN), (1.5, BLUE), (5.7, AMBER)):
            road = grown(start)
            paths.append(m.VMobject(color=color, stroke_width=6).set_points_as_corners([at(8 * k / 120, road(8 * k / 120)) for k in range(121)]).set_z_index(4))
        self.play(m.Create(paths[0]), run_time=3, rate_func=m.linear)
        self.play(m.Create(paths[1]), m.Create(paths[2]), run_time=2.4, rate_func=m.linear)
        when = math.log(ROOM / low - 1) / RATE
        middle = m.Dot(at(when, ROOM / 2), radius=0.12, color=RED).set_z_index(6)
        fast = words("crece más rápido en $P = K/2$", size=30, color=RED).move_to([3.8, -1.3, 0])
        self.play(m.FadeIn(middle), m.FadeIn(fast))
        answer = tex(r"P(t) = \frac{K}{1 + A e^{-kt}}", size=46).move_to([3.8, -2.5, 0])
        self.play(m.FadeIn(answer))
        self.wait(1)
        end = words("Grande o pequeña, la población termina acercándose a $K$", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
