import math
import manimgx as m
from style import Piece, Space, tex, words, blend, tiles, MUTED, DIM, DEEP, BLUE, TEAL, GREEN, AMBER, ORANGE, RED, INK

AROUND = 36


def spin(r, along, turn):
    return (r * math.cos(turn), along - 2, r * math.sin(turn))


class Room(Piece):
    def construct(self):
        title = words("Una región que gira alrededor del eje", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        space = Space(center=(-3.5, -0.6), unit=1.0, turn=-28, tilt=14)
        axis = space.line((0, -2.6, 0), (0, 2.7, 0), MUTED, 3, layer=5)
        profile = space.curve(lambda t: (0, t - 2, math.sqrt(t)), 0, 4, AMBER, 6, layer=6)
        edge = [(0, -2 + 4 * (k / 40) ** 2, 2 * k / 40) for k in range(41)]
        flat = space.patch([*edge, (0, 2, 0)], AMBER, 0.35, layer=4)
        rule = tex(r"y = \sqrt{x}, \quad 0 \le x \le 4", size=46, color=AMBER).move_to([3.8, 2.0, 0])
        self.play(m.FadeIn(title), m.FadeIn(axis), m.FadeIn(flat), m.FadeIn(profile), m.FadeIn(rule))
        self.wait(0.5)
        angle = m.ValueTracker(0.02)

        def swept():
            far = math.pi / 2 + angle.get_value()
            count = max(1, round(AROUND * angle.get_value() / (2 * math.pi)))
            faces = tiles(lambda t, turn: spin(2 * t, 4 * t * t, turn), (0, 1), (math.pi / 2, far), (12, count), (DEEP, TEAL, GREEN), (-2, 2))
            return space.stack(faces, 0.85).set_z_index(1)

        shell = m.always_redraw(swept)
        self.add(shell)
        self.play(angle.animate.set_value(2 * math.pi), run_time=3)
        self.wait(0.4)

        def facing(normal):
            a = math.radians(space.turn.get_value())
            toward = (math.cos(a) * math.cos(space.tilt), math.sin(a) * math.cos(space.tilt), math.sin(space.tilt))
            return sum(p * q for p, q in zip(normal, toward)) > 0

        def pile(count, outer, inner, opacity=1.0):
            width = 4 / count
            near_end = math.sin(math.radians(space.turn.get_value())) > 0
            group = m.VGroup()

            def face(corners, color, line=0.5):
                group.add(m.Polygon(*[space.at(p) for p in corners], color=color, fill_color=color, fill_opacity=opacity, stroke_width=line))

            turns = [2 * math.pi * k / AROUND for k in range(AROUND + 1)]
            for k in range(count) if near_end else range(count - 1, -1, -1):
                low, high = k * width, (k + 1) * width
                big, small = outer((low + high) / 2), inner((low + high) / 2)
                for a, b in zip(turns, turns[1:]):
                    mid = (a + b) / 2
                    if small and facing((-math.cos(mid), 0, -math.sin(mid))):
                        face([spin(small, low, a), spin(small, low, b), spin(small, high, b), spin(small, high, a)], blend([DEEP, ORANGE], 0.55 - 0.35 * math.sin(mid)))
                for a, b in zip(turns, turns[1:]):
                    mid = (a + b) / 2
                    if facing((math.cos(mid), 0, math.sin(mid))):
                        face([spin(big, low, a), spin(big, low, b), spin(big, high, b), spin(big, high, a)], blend([DEEP, TEAL, GREEN], 0.5 + 0.5 * math.sin(mid)))
                front = high if near_end else low
                for a, b in zip(turns, turns[1:]):
                    face([spin(small, front, a), spin(small, front, b), spin(big, front, b), spin(big, front, a)], blend([DEEP, BLUE], 0.35 + 0.65 * (k + 1) / count))
                group.add(m.VMobject(color="#000000", stroke_width=1.6).set_points_as_corners([space.at(spin(big, front, a)) for a in turns]))
            return group.set_z_index(1)

        disk = tex(r"\pi\, r(x)^2 \, \Delta x", size=46).move_to([3.8, 1.0, 0])
        each = words("cada disco es un cilindro muy corto", size=28, color=MUTED).move_to([3.8, 0.35, 0])
        none = lambda x: 0

        def volume(count):
            return sum((k + 0.5) * 4 / count for k in range(count)) * 4 / count

        boxes = pile(8, math.sqrt, none)
        tally = words("8 discos", size=30, color=MUTED).move_to([3.8, -0.4, 0])
        self.play(m.FadeOut(shell), m.FadeOut(flat), m.FadeOut(profile), m.FadeIn(boxes), m.FadeIn(disk), m.FadeIn(each), m.FadeIn(tally))
        self.wait(0.9)
        for count in (16, 40):
            fresh = pile(count, math.sqrt, none)
            self.remove(tally)
            tally = words(f"{count} discos", size=30, color=MUTED).move_to([3.8, -0.4, 0])
            self.add(tally)
            self.play(m.FadeIn(fresh), m.FadeOut(boxes), run_time=0.8)
            self.wait(0.6)
            boxes = fresh
        first = tex(r"V = \int_0^4 \pi x \, dx = 8\pi", size=46, color=GREEN).move_to([3.8, -1.4, 0])
        self.play(m.FadeIn(first))
        self.wait(1)
        live = m.always_redraw(lambda: pile(20, math.sqrt, none))
        self.remove(boxes)
        self.add(live)
        self.play(m.FadeOut(disk), m.FadeOut(each), m.FadeOut(tally), first.animate.move_to([3.8, 0.9, 0]), space.turn.animate.set_value(38), run_time=2.4)
        hollow = m.always_redraw(lambda: pile(20, math.sqrt, lambda x: x / 2))
        hole = words("si se quita el cono $y = \\frac{x}{2}$, quedan arandelas", size=28, color=ORANGE).move_to([3.8, -0.1, 0])
        self.play(m.FadeOut(live), m.FadeIn(hollow), m.FadeIn(hole))
        ring = tex(r"\pi \left( R^2 - r^2 \right) \Delta x", size=44).move_to([3.8, -1.0, 0])
        self.play(m.FadeIn(ring), space.turn.animate.set_value(58), run_time=1.6)
        second = tex(r"V = \int_0^4 \pi \Big( x - \frac{x^2}{4} \Big) dx = \frac{8\pi}{3}", size=42, color=GREEN).move_to([3.8, -2.2, 0])
        self.play(m.FadeIn(second))
        self.wait(1.2)
        end = words("El volumen se obtiene al integrar el área de cada corte", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
