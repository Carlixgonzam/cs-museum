import math
import manimgx as m
from style import Piece, blend, tex, words, MUTED, DIM, DEEP, BLUE, AMBER, GREEN, RED

LEFT, GROUND, UNIT = -5.9, -1.2, 2.4
STRIPS = 24


class Room(Piece):
    def construct(self):
        title = words("¿Dónde poner el apoyo para que no se caiga?", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        prop, lean, uneven = m.ValueTracker(1), m.ValueTracker(0), m.ValueTracker(0)

        def at(x, y):
            p, a = prop.get_value(), lean.get_value()
            dx, dy = x - p, y
            return [LEFT + UNIT * (p + dx * math.cos(a) - dy * math.sin(a)), GROUND + UNIT * (dx * math.sin(a) + dy * math.cos(a)), 0]

        def board():
            plate = m.VGroup()
            for k in range(STRIPS):
                a, b = 2 * k / STRIPS, 2 * (k + 1) / STRIPS
                weight = 0.5 + uneven.get_value() * ((a + b) / 4 - 0.5)
                color = blend(("#12202c", DEEP, BLUE, "#9cc4f2"), weight)
                plate.add(m.Polygon(at(a, 0), at(b, 0), at(b, 1), at(a, 1), color=color, fill_color=color, fill_opacity=1, stroke_width=1))
            return plate

        plate = m.always_redraw(board)
        wedge = m.always_redraw(lambda: m.Polygon(
            [LEFT + UNIT * prop.get_value(), GROUND, 0], [LEFT + UNIT * prop.get_value() - 0.32, GROUND - 0.62, 0],
            [LEFT + UNIT * prop.get_value() + 0.32, GROUND - 0.62, 0], color=AMBER, fill_color=AMBER, fill_opacity=0.9, stroke_width=2))
        floor = m.Line([LEFT - 0.5, GROUND - 0.64, 0], [LEFT + 2 * UNIT + 0.5, GROUND - 0.64, 0], color=DIM, stroke_width=3)
        ruler = m.VGroup()
        for value, name in ((0, "0"), (1, "1"), (4 / 3, r"\frac{4}{3}"), (2, "2")):
            ruler.add(m.Line([LEFT + UNIT * value, GROUND - 0.7, 0], [LEFT + UNIT * value, GROUND - 0.85, 0], color=MUTED, stroke_width=2))
            ruler.add(tex(name, size=30, color=MUTED).move_to([LEFT + UNIT * value, GROUND - 1.32, 0]))
        self.play(m.FadeIn(title), m.FadeIn(floor), m.FadeIn(ruler))
        self.play(m.FadeIn(plate), m.FadeIn(wedge))
        even = words("densidad constante: se apoya en la mitad", size=32, color=MUTED).move_to([3.8, 2.0, 0])
        self.play(m.FadeIn(even))
        self.wait(1.2)
        heavier = tex(r"\delta(x, y) = x", size=44, color=BLUE).move_to([3.8, 1.2, 0])
        note = words("ahora pesa más hacia la derecha", size=30, color=MUTED).move_to([3.8, 0.6, 0])
        self.play(uneven.animate.set_value(1), m.FadeIn(heavier), m.FadeIn(note), run_time=1.4)
        self.play(lean.animate.set_value(-0.2), run_time=1.4)
        self.wait(0.8)
        mass = tex(r"M = \int_0^1 \! \int_0^2 x\, dx\, dy = 2", size=40).move_to([3.8, -0.4, 0])
        self.play(m.FadeIn(mass))
        mean = tex(r"\bar{x} = \frac{1}{M} \int_0^1 \! \int_0^2 x \cdot x\, dx\, dy = \frac{4}{3}", size=40, color=AMBER).move_to([3.8, -1.6, 0])
        self.play(m.FadeIn(mean))
        self.wait(0.8)
        self.play(lean.animate.set_value(0), run_time=0.8)
        self.play(prop.animate.set_value(4 / 3), run_time=1.6)
        center = m.Dot([LEFT + UNIT * 4 / 3, GROUND + UNIT / 2, 0], radius=0.1, color=AMBER).set_z_index(5)
        drop = m.DashedLine([LEFT + UNIT * 4 / 3, GROUND + UNIT / 2, 0], [LEFT + UNIT * 4 / 3, GROUND, 0], color=AMBER, stroke_width=3).set_z_index(4)
        both = tex(r"(\bar{x}, \bar{y}) = \left(\tfrac{4}{3}, \tfrac{1}{2}\right)", size=44, color=GREEN).move_to([3.8, -2.8, 0])
        self.play(m.FadeIn(center), m.FadeIn(drop), m.FadeIn(both))
        self.play(lean.animate.set_value(0.04), run_time=0.5)
        self.play(lean.animate.set_value(-0.03), run_time=0.5)
        self.play(lean.animate.set_value(0), run_time=0.5)
        end = words("El centro de masa es el promedio de la posición, pesado por la densidad", size=34).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
