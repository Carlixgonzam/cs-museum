from itertools import product

import manimgx as m
from style import Piece, Space, blend, tex, words, MUTED, DEEP, TEAL, BLUE, AMBER, RED, GREEN


class Room(Piece):
    def construct(self):
        space = Space(center=(-3.6, -0.5), unit=1.2, turn=32, tilt=28)
        title = words("Contar lo que sale de una caja", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        gap, hush = m.ValueTracker(0), m.ValueTracker(1)
        shades = (blend((DEEP, TEAL), 0.25), blend((DEEP, TEAL), 0.8), TEAL)
        cells = list(product((-0.5, 0.5), repeat=3))

        def center(cell):
            return [c * (1 + gap.get_value()) for c in cell]

        def boxes():
            faces = []
            for cell in cells:
                middle = center(cell)
                for axis in range(3):
                    one, two = [k for k in range(3) if k != axis]
                    corners = []
                    for p, q in ((-0.5, -0.5), (0.5, -0.5), (0.5, 0.5), (-0.5, 0.5)):
                        spot = list(middle)
                        spot[axis] += 0.5
                        spot[one] += p
                        spot[two] += q
                        corners.append(tuple(spot))
                    faces.append((corners, shades[axis]))
            return space.stack(faces, opacity=0.95, edge=1.4)

        def arrows(outer):
            def draw():
                group = m.VGroup()
                for cell in cells:
                    middle = center(cell)
                    for axis in range(3):
                        if (cell[axis] > 0) != outer:
                            continue
                        start = list(middle)
                        start[axis] += 0.5
                        end = list(start)
                        end[axis] += 0.6 if outer else 0.42 * max(hush.get_value(), 0.02)
                        group.add(space.pointer(start, end, AMBER if outer else RED, 6 if outer else 5))
                return group

            return draw

        block = space.live(boxes, 1)
        out = space.live(arrows(True), 4)
        rule = tex("F = (x, y, z)", size=44).move_to([3.8, 2.1, 0])
        size = words("un cubo de lado 2, con centro en el origen", size=28, color=MUTED).move_to([3.8, 1.5, 0])
        self.play(m.FadeIn(title), m.FadeIn(block), m.FadeIn(rule), m.FadeIn(size))
        self.play(m.FadeIn(out))
        outside = tex(r"6 \text{ caras} \times (1 \cdot 4) = 24", size=42, color=AMBER).move_to([3.8, 0.7, 0])
        self.play(m.FadeIn(outside))
        self.play(space.turn.animate.set_value(55), run_time=2)
        self.wait(0.4)

        inside = space.live(arrows(False), 3)
        self.play(gap.animate.set_value(1.0), run_time=2)
        self.play(m.FadeIn(inside))
        each = words("de cada cubito sale divergencia por volumen: $3 \\cdot 1$", size=27, color=MUTED).move_to([3.8, -0.1, 0])
        self.play(m.FadeIn(each))
        self.play(space.turn.animate.set_value(35), run_time=2.2)
        whole = tex(r"8 \times 3 = 24", size=42, color=GREEN).move_to([3.8, -0.75, 0])
        self.play(m.FadeIn(whole))
        self.wait(0.6)
        cancel = words("al juntarlos, lo que sale de uno entra en el vecino", size=28, color=RED).move_to([3.8, -1.5, 0])
        self.play(m.FadeIn(cancel))
        self.play(gap.animate.set_value(0), hush.animate.set_value(0), run_time=2.4)
        self.play(m.FadeOut(inside), run_time=0.3)
        law = tex(r"\iint_{\partial W} F \cdot dS = \iiint_W \operatorname{div} F\, dV", size=42).move_to([3.8, -2.6, 0])
        self.play(m.FadeIn(law))
        self.play(space.turn.animate.set_value(60), run_time=2)
        end = words("Lo que sale por la superficie es lo que se produce adentro", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
