import manimgx as m
from style import Piece, Space, blend, tex, words, MUTED, DEEP, TEAL, GREEN, BLUE, AMBER, RED

CORNERS = [(0, 0, 0), (2, 0, 0), (0, 2, 0), (0, 0, 2)]


def cubes(n):
    side = 2 / n
    last = n - 2
    faces = []
    for i in range(last + 1):
        for j in range(last + 1 - i):
            k = last - i - j
            x, y, z = i * side, j * side, k * side
            a, b, c = x + side, y + side, z + side
            faces.append(([(x, y, c), (a, y, c), (a, b, c), (x, b, c)], GREEN))
            faces.append(([(a, y, z), (a, b, z), (a, b, c), (a, y, c)], blend((DEEP, TEAL), 0.35)))
            faces.append(([(x, b, z), (a, b, z), (a, b, c), (x, b, c)], blend((DEEP, TEAL), 0.85)))
    total = (last + 1) * (last + 2) * (last + 3) // 6
    return faces, total, total * side ** 3


class Room(Piece):
    def construct(self):
        space = Space(center=(-3.6, -1.1), unit=1.55, turn=35, tilt=28)
        title = words("Llenar un sólido con cubitos", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        solid = tex(r"x + y + z \le 2, \quad x, y, z \ge 0", size=40).move_to([3.8, 2.1, 0])
        edges = m.VGroup(*[space.line(p, q, MUTED, 3, layer=3) for i, p in enumerate(CORNERS) for q in CORNERS[i + 1:]])
        self.play(m.FadeIn(title), m.FadeIn(space.axes(reach=2.3, height=2.5)), m.FadeIn(edges), m.FadeIn(solid))
        self.play(space.turn.animate.set_value(55), run_time=1.6)
        shown = None
        for n, turn in ((4, 35), (8, 55), (16, 40)):
            faces, count, volume = cubes(n)
            pile = space.solid(faces, opacity=1, edge=0.8, layer=2)
            label = words(f"{count} cubitos", size=32, color=MUTED).move_to([3.8, 1.2, 0])
            size = m.DecimalNumber(volume, num_decimal_places=3, font_size=58, color=AMBER).move_to([3.8, 0.5, 0])
            if shown:
                self.play(*[m.FadeOut(part) for part in shown], run_time=0.3)
            self.play(m.FadeIn(pile), m.FadeIn(label), m.FadeIn(size), run_time=0.6)
            self.play(space.turn.animate.set_value(turn), run_time=1.6)
            shown = (pile, label, size)
        self.play(*[m.FadeOut(part) for part in shown], run_time=0.5)

        second = words("Ahora con límites: una barra, una tajada, todo", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(second))
        x, y, z = m.ValueTracker(0.5), m.ValueTracker(0.4), m.ValueTracker(0.001)
        bar = space.live(lambda: space.segment((x.get_value(), y.get_value(), 0), (x.get_value(), y.get_value(), z.get_value()), RED, 9), 5)
        integral = tex(r"\int_0^2", r"\int_0^{2-x}", r"\int_0^{2-x-y}", "dz", "\\, dy", "\\, dx", size=46).move_to([3.8, 0.75, 0])
        for k, color in ((0, GREEN), (1, AMBER), (2, RED), (3, RED), (4, AMBER), (5, GREEN)):
            integral[k].set_color(color)
        self.play(m.FadeIn(bar), m.FadeIn(integral[2]), m.FadeIn(integral[3]))
        self.play(z.animate.set_value(1.1), run_time=1.2)

        def slab():
            a, b = x.get_value(), y.get_value()
            return m.Polygon(*[space.at(p) for p in ((a, 0, 0), (a, b, 0), (a, b, 2 - a - b), (a, 0, 2 - a))], color=AMBER,
                             fill_color=AMBER, fill_opacity=0.55, stroke_width=2)

        self.remove(bar)
        bar = space.live(lambda: space.segment((x.get_value(), y.get_value(), 0),
                                               (x.get_value(), y.get_value(), max(2 - x.get_value() - y.get_value(), 0.01)), RED, 9), 5)
        self.add(bar)
        self.play(y.animate.set_value(0.01), run_time=0.8)
        sheet = space.live(slab, 4)
        self.add(sheet)
        self.play(y.animate.set_value(1.49), m.FadeIn(integral[1]), m.FadeIn(integral[4]), run_time=1.8)
        self.play(m.FadeOut(bar), run_time=0.4)
        self.remove(sheet)

        def whole():
            a = x.get_value()
            return m.Polygon(*[space.at(p) for p in ((a, 0, 0), (a, 2 - a, 0), (a, 0, 2 - a))], color=GREEN,
                             fill_color=GREEN, fill_opacity=0.6, stroke_width=2)

        cut = space.live(whole, 4)
        self.add(cut)
        self.play(x.animate.set_value(0.02), run_time=0.8)
        self.play(x.animate.set_value(1.97), m.FadeIn(integral[0]), m.FadeIn(integral[5]), run_time=2)
        self.play(x.animate.set_value(0.6), run_time=1.2)
        result = tex(r"= \frac{4}{3}", size=52).move_to([3.8, -0.7, 0])
        mass = words("con la densidad adentro, la integral da la masa", size=28, color=MUTED).move_to([3.8, -1.9, 0])
        self.play(m.FadeIn(result))
        self.play(m.FadeIn(mass))
        end = words("Tres integrales: primero la barra, luego la tajada, luego el sólido", size=34).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(second), m.FadeIn(end))
        self.wait(3)
