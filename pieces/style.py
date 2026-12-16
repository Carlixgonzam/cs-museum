import math

import manimgx as m

BG = "#000000"
INK = "#FFFFFF"
MUTED = "#8B949E"
DIM = "#3A414A"
BLUE = "#3B7DD8"
DEEP = "#2D5F8A"
TEAL = "#1F9E89"
GREEN = "#5CC48E"
AMBER = "#F7D96F"
ORANGE = "#C8734A"
RED = "#E06C5E"
PURPLE = "#8E5CC4"

RAINBOW = [BLUE, TEAL, GREEN, AMBER, ORANGE, RED, PURPLE]


def tex(*parts, size=40, color=INK):
    return m.MathTex(*parts, font_size=size, color=color)


def words(s, size=32, color=INK):
    return m.Tex(s, font_size=size, color=color)


class Piece(m.Scene):
    def setup(self):
        self.camera.background_color = BG


class Plane:
    def __init__(self, center=(0, 0), unit=0.8):
        self.center = center
        self.unit = unit

    def at(self, x, y):
        return [self.center[0] + self.unit * x, self.center[1] + self.unit * y, 0]

    def arrow(self, x, y, color, start=(0, 0), width=6):
        return m.Arrow(self.at(*start), self.at(x, y), buff=0, color=color, stroke_width=width,
                       max_tip_length_to_length_ratio=0.2, tip_length=0.22)

    def grid(self, reach, matrix=((1, 0), (0, 1)), color=DIM):
        (a, b), (c, d) = matrix

        def moved(x, y):
            return self.at(a * x + b * y, c * x + d * y)

        lines = m.VGroup()
        for k in range(-reach, reach + 1):
            width = 2.6 if k == 0 else 1.2
            shade = MUTED if k == 0 else color
            lines.add(m.Line(moved(k, -reach), moved(k, reach), color=shade, stroke_width=width))
            lines.add(m.Line(moved(-reach, k), moved(reach, k), color=shade, stroke_width=width))
        return lines

    def field(self, flow, across, tall, step=0.5, stretch=0.3, colors=(DEEP, TEAL, GREEN, AMBER)):
        spots = [(-across + step * i, -tall + step * j) for i in range(round(2 * across / step) + 1)
                 for j in range(round(2 * tall / step) + 1)]
        sizes = {spot: math.hypot(*flow(*spot)) for spot in spots}
        top = max(sizes.values())
        arrows = m.VGroup()
        for (x, y), size in sizes.items():
            if size < 1e-6:
                continue
            u, v = flow(x, y)
            reach = stretch * (0.45 + 0.55 * size / top) / size
            arrows.add(m.Arrow(self.at(x - reach * u / 2, y - reach * v / 2), self.at(x + reach * u / 2, y + reach * v / 2),
                               buff=0, color=blend(colors, size / top), stroke_width=3, tip_length=0.11,
                               max_tip_length_to_length_ratio=0.4))
        return arrows


class Net:
    def __init__(self, spots, arcs, directed=True, radius=0.36):
        self.spots = spots
        self.directed = directed
        self.radius = radius
        self.arcs = {pair: self.arc(*pair) for pair in arcs}
        self.balls = {name: m.Circle(radius=radius, color=MUTED, fill_color=BG, fill_opacity=1, stroke_width=4)
                      .move_to([*spot, 0]).set_z_index(2) for name, spot in spots.items()}
        self.letters = {name: tex(name, size=38).move_to([*spot, 0]).set_z_index(4) for name, spot in spots.items()}

    def arc(self, a, b, color=MUTED, width=4):
        start, end = [*self.spots[a], 0], [*self.spots[b], 0]
        if not self.directed:
            return m.Line(start, end, color=color, stroke_width=width)
        return m.Arrow(start, end, buff=self.radius + 0.03, color=color, stroke_width=width, tip_length=0.2,
                       max_tip_length_to_length_ratio=0.25)

    def parts(self):
        return [*self.arcs.values(), *self.balls.values(), *self.letters.values()]


def matrix(rows, colors=None, size=48, gap=1.0):
    line = size / 66
    across = len(rows[0])
    cells = m.VGroup()
    for i, row in enumerate(rows):
        for j, value in enumerate(row):
            shade = colors[j] if colors else INK
            spot = [(j - (across - 1) / 2) * gap, ((len(rows) - 1) / 2 - i) * line, 0]
            cells.add(tex(str(value), size=size, color=shade).move_to(spot))
    tall = len(rows) * line + 0.15
    side = across * gap / 2 + 0.05
    edges = m.VGroup()
    for sign in (-1, 1):
        edges.add(m.VMobject(color=INK, stroke_width=3).set_points_as_corners([
            [sign * (side - 0.13), tall / 2, 0], [sign * side, tall / 2, 0],
            [sign * side, -tall / 2, 0], [sign * (side - 0.13), -tall / 2, 0],
        ]))
    return m.VGroup(cells, edges)


def blend(colors, share):
    spot = share * (len(colors) - 1)
    k = min(int(spot), len(colors) - 2)
    ends = [[int(c[i:i + 2], 16) for i in (1, 3, 5)] for c in (colors[k], colors[k + 1])]
    return "#" + "".join(f"{round(p + (q - p) * (spot - k)):02x}" for p, q in zip(*ends))


def tiles(point, across, along, steps=(14, 14), colors=(DEEP, TEAL, GREEN), span=None):
    us = [across[0] + (across[1] - across[0]) * k / steps[0] for k in range(steps[0] + 1)]
    vs = [along[0] + (along[1] - along[0]) * k / steps[1] for k in range(steps[1] + 1)]
    corners = [[point(u, v) for u, v in ((a, c), (b, c), (b, d), (a, d))]
               for a, b in zip(us, us[1:]) for c, d in zip(vs, vs[1:])]
    heights = [sum(p[2] for p in tile) / 4 for tile in corners]
    low, high = span or (min(heights), max(heights))
    return [(tile, blend(colors, min(max((h - low) / ((high - low) or 1), 0), 1))) for tile, h in zip(corners, heights)]


class Space:
    def __init__(self, center=(-3.5, -0.6), unit=1.0, turn=35, tilt=28):
        self.center = center
        self.unit = unit
        self.turn = m.ValueTracker(turn)
        self.tilt = math.radians(tilt)

    def at(self, p):
        x, y, z = p
        a = math.radians(self.turn.get_value())
        across = -x * math.sin(a) + y * math.cos(a)
        away = x * math.cos(a) + y * math.sin(a)
        up = z * math.cos(self.tilt) - away * math.sin(self.tilt)
        return [self.center[0] + self.unit * across, self.center[1] + self.unit * up, 0]

    def live(self, draw, layer=0):
        return m.always_redraw(lambda: draw().set_z_index(layer))

    def segment(self, a, b, color, width=3):
        start, end = self.at(a), self.at(b)
        if math.dist(start, end) < 0.01:
            end = [start[0] + 0.01, start[1], 0]
        return m.Line(start, end, color=color, stroke_width=width)

    def line(self, a, b, color, width=3, layer=0):
        return self.live(lambda: self.segment(a, b, color, width), layer)

    def dashes(self, a, b, color, width=3, layer=0):
        return self.live(lambda: m.DashedLine(self.at(a), self.at(b), color=color, stroke_width=width), layer)

    def pointer(self, start, end, color, width=6):
        a, b = self.at(start), self.at(end)
        if math.dist(a, b) < 0.05:
            return m.Dot(a, radius=0.03, color=color)
        return m.Arrow(a, b, buff=0, color=color, stroke_width=width, tip_length=0.22,
                       max_tip_length_to_length_ratio=0.25)

    def arrow(self, p, color, start=(0, 0, 0), width=6, layer=3):
        grown = m.ValueTracker(0)

        def draw():
            g = grown.get_value()
            end = [s + g * (e - s) for s, e in zip(start, p)]
            return self.pointer(start, end, color, width)

        shape = self.live(draw, layer)
        shape.grown = grown
        return shape

    def patch(self, corners, color, opacity=0.35, layer=1):
        return self.live(lambda: m.Polygon(*[self.at(c) for c in corners], color=color, fill_color=color,
                                           fill_opacity=opacity, stroke_width=1.5), layer)

    def dot(self, p, color, radius=0.08, layer=4):
        return self.live(lambda: m.Dot(self.at(p), radius=radius, color=color), layer)

    def outside(self, p, gap=0.32):
        x, y, _ = self.at(p)
        dx, dy = x - self.center[0], y - self.center[1]
        length = math.hypot(dx, dy) or 1
        return [x + gap * dx / length, y + gap * dy / length, 0]

    def label(self, text, p, shift=None, size=38, color=INK):
        name = tex(text, size=size, color=color).set_z_index(6)

        def follow(mob):
            x, y, _ = self.at(p)
            mob.move_to([x + shift[0], y + shift[1], 0] if shift else self.outside(p))

        follow(name)
        return name.add_updater(follow)

    def depth(self, p):
        x, y, z = p
        a = math.radians(self.turn.get_value())
        return (x * math.cos(a) + y * math.sin(a)) * math.cos(self.tilt) + z * math.sin(self.tilt)

    def curve(self, point, low, high, color, width=5, layer=3, steps=60):
        def draw():
            ts = [low + (high - low) * k / steps for k in range(steps + 1)]
            return m.VMobject(color=color, stroke_width=width).set_points_as_corners([self.at(point(t)) for t in ts])

        return self.live(draw, layer)

    def stack(self, faces, opacity=0.9, edge=0.6):
        ordered = sorted(faces, key=lambda face: sum(self.depth(p) for p in face[0]) / len(face[0]))
        return m.VGroup(*[
            m.Polygon(*[self.at(p) for p in corners], color=BG, fill_color=color, fill_opacity=opacity, stroke_width=edge)
            for corners, color in ordered
        ])

    def solid(self, faces, opacity=0.9, edge=0.6, layer=1):
        return self.live(lambda: self.stack(faces, opacity, edge), layer)

    def surface(self, point, across, along, steps=(14, 14), colors=(DEEP, TEAL, GREEN), opacity=0.9, layer=1):
        return self.solid(tiles(point, across, along, steps, colors), opacity=opacity, layer=layer)

    def floor(self, reach=2, color="#232931"):
        def draw():
            lines = m.VGroup()
            for k in range(-reach, reach + 1):
                lines.add(self.segment((k, -reach, 0), (k, reach, 0), color, 1.4))
                lines.add(self.segment((-reach, k, 0), (reach, k, 0), color, 1.4))
            return lines

        return self.live(draw, -1)

    def square_corner(self, a, b, size=0.28, at=(0, 0, 0), layer=3):
        def step(v):
            length = math.hypot(*v)
            return [size * c / length for c in v]

        one, two = step(a), step(b)
        corners = [one, [p + q for p, q in zip(one, two)], two]

        def draw():
            points = [self.at([o + c for o, c in zip(at, corner)]) for corner in corners]
            return m.VMobject(color=MUTED, stroke_width=2.5).set_points_as_corners(points)

        return self.live(draw, layer)

    def axes(self, reach=2.4, height=2.4, below=0.0):
        return m.VGroup(
            self.line((-reach, 0, 0), (reach, 0, 0), DIM, 2),
            self.line((0, -reach, 0), (0, reach, 0), DIM, 2),
            self.line((0, 0, -below), (0, 0, height), DIM, 2),
        )


def grow(scene, *arrows, run_time=1.0):
    scene.add(*arrows)
    scene.play(*[a.grown.animate.set_value(1) for a in arrows], run_time=run_time)


def bow(a, b, bend=0.0, start=0.0, end=0.0, steps=60):
    dx, dy = b[0] - a[0], b[1] - a[1]
    middle = [(a[0] + b[0]) / 2 - bend * dy, (a[1] + b[1]) / 2 + bend * dx]
    points = []
    for k in range(steps + 1):
        t = k / steps
        x, y = [(1 - t) ** 2 * p + 2 * t * (1 - t) * q + t * t * r for p, q, r in zip(a, middle, b)]
        if math.dist((x, y), a[:2]) >= start and math.dist((x, y), b[:2]) >= end:
            points.append([x, y, 0])
    return points


def flight(points, color=MUTED, width=4, tip=0.2):
    last = points[-1]
    back = next((p for p in reversed(points) if math.dist(p, last) >= tip), points[0])
    reach = math.dist(back, last) or 1
    ux, uy = (last[0] - back[0]) / reach, (last[1] - back[1]) / reach
    body = [p for p in points if math.dist(p, last) >= tip * 0.8] or [points[0]]
    base = [last[0] - tip * ux, last[1] - tip * uy, 0]
    wing = tip * 0.42
    return m.VGroup(
        m.VMobject(color=color, stroke_width=width).set_points_as_corners([*body, base]),
        m.Polygon(last, [base[0] - wing * uy, base[1] + wing * ux, 0], [base[0] + wing * uy, base[1] - wing * ux, 0],
                  color=color, fill_color=color, fill_opacity=1, stroke_width=0),
    )


class Machine:
    def __init__(self, spots, radius=0.42):
        self.spots = spots
        self.radius = radius

    def at(self, name):
        return [*self.spots[name], 0]

    def state(self, name, text=None, final=False, size=38, color=INK):
        rings = [m.Circle(radius=self.radius, color=color, stroke_width=4).move_to(self.at(name))]
        if final:
            rings.append(m.Circle(radius=self.radius - 0.09, color=color, stroke_width=3).move_to(self.at(name)))
        return m.VGroup(*rings, tex(text or name, size=size, color=color).move_to(self.at(name))).set_z_index(3)

    def glow(self, name, color=AMBER):
        return m.Circle(radius=self.radius, color=color, fill_color=color, fill_opacity=0.4, stroke_width=7).move_to(self.at(name)).set_z_index(2)

    def edge(self, start, end, text="", bend=0.0, color=MUTED, size=34, gap=0.3):
        a, b = self.at(start), self.at(end)
        points = bow(a, b, bend, self.radius + 0.04, self.radius + 0.06)
        length = math.dist(a, b)
        side = -1 if bend < 0 else 1
        nx, ny = -(b[1] - a[1]) / length * side, (b[0] - a[0]) / length * side
        top = points[len(points) // 2]
        label = tex(text, size=size, color=color).move_to([top[0] + gap * nx, top[1] + gap * ny, 0]) if text else m.VGroup()
        return m.VGroup(flight(points, color), label)

    def loop(self, name, text="", angle=90, color=MUTED, size=34, gap=0.3):
        x, y, _ = self.at(name)
        turn = math.radians(angle)
        reach, ring = self.radius + 0.24, 0.3
        cx, cy = x + reach * math.cos(turn), y + reach * math.sin(turn)
        around = [[cx + ring * math.cos(turn + math.pi - k * math.pi / 40), cy + ring * math.sin(turn + math.pi - k * math.pi / 40), 0] for k in range(81)]
        points = [p for p in around if math.dist(p[:2], (x, y)) >= self.radius + 0.05]
        far = reach + ring + gap
        label = tex(text, size=size, color=color).move_to([x + far * math.cos(turn), y + far * math.sin(turn), 0]) if text else m.VGroup()
        return m.VGroup(flight(points, color, tip=0.17), label)

    def entry(self, name, angle=180, color=MUTED):
        x, y, _ = self.at(name)
        turn = math.radians(angle)
        far, near = self.radius + 0.65, self.radius + 0.06
        return flight([[x + r * math.cos(turn), y + r * math.sin(turn), 0] for r in [far + (near - far) * k / 20 for k in range(21)]], color)


def tape(symbols, left, level, side=0.62, size=38, color=INK):
    cells = m.VGroup()
    for k, symbol in enumerate(symbols):
        spot = [left + side * (k + 0.5), level, 0]
        box = m.Square(side_length=side, color=MUTED, stroke_width=2).move_to(spot)
        cells.add(m.VGroup(box, tex(symbol, size=size, color=color).move_to(spot) if symbol.strip() else m.VGroup()))
    return cells


class Tree:
    def __init__(self, left, spots, links, colors):
        self.nodes = {name: tex(text, size=40, color=colors.get(text, INK)).move_to([left + x, y, 0]) for name, (text, x, y) in spots.items()}
        self.lines = []
        for a, b in links:
            p, q = self.nodes[a].get_center(), self.nodes[b].get_center()
            reach = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
            ux, uy = (q[0] - p[0]) / reach, (q[1] - p[1]) / reach
            self.lines.append(m.Line([p[0] + 0.27 * ux, p[1] + 0.27 * uy, 0], [q[0] - 0.27 * ux, q[1] - 0.27 * uy, 0], color=MUTED, stroke_width=3))
        self.all = m.VGroup(*self.lines, *self.nodes.values())

    def value(self, name, number, color, side=0.42):
        x, y, _ = self.nodes[name].get_center()
        return tex(str(number), size=34, color=color).move_to([x + side, y + 0.2, 0])
