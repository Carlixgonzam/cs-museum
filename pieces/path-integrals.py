import math
import manimgx as m
from style import Piece, Space, blend, tex, words, MUTED, DEEP, TEAL, GREEN, AMBER, BLUE


class Room(Piece):
    def construct(self):
        space = Space(center=(-3.4, -0.6), unit=1.05, turn=50, tilt=26)
        title = words("El área de una cortina", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        bend, far = m.ValueTracker(1), m.ValueTracker(0.02)

        def base(s):
            b = max(bend.get_value(), 0.001)
            radius = 2 / b
            return radius * math.sin(s / radius), 2 - radius * (1 - math.cos(s / radius))

        def tall(s):
            return 2 * math.cos(s / 2)

        def drape():
            end = -math.pi + 2 * math.pi * far.get_value()
            strips = m.VGroup()
            count = max(round(40 * far.get_value()), 1)
            marks = [-math.pi + (end + math.pi) * k / count for k in range(count + 1)]
            for p, q in zip(marks, marks[1:]):
                color = blend((DEEP, TEAL, GREEN), tall((p + q) / 2) / 2)
                a, b = base(p), base(q)
                strips.add(m.Polygon(space.at((*a, 0)), space.at((*b, 0)), space.at((*b, tall(q))), space.at((*a, tall(p))),
                                     color=color, fill_color=color, fill_opacity=0.75, stroke_width=1))
            return strips

        curtain = space.live(drape, 2)
        road = space.live(lambda: m.VMobject(color=BLUE, stroke_width=6).set_points_as_corners(
            [space.at((*base(-math.pi + 2 * math.pi * k / 60), 0)) for k in range(61)]), 3)
        rim = space.live(lambda: m.VMobject(color=AMBER, stroke_width=4).set_points_as_corners(
            [space.at((*base(s), tall(s))) for s in [-math.pi + 2 * math.pi * far.get_value() * k / 60 for k in range(61)]]), 3)
        path = words("el camino: un semicírculo de radio 2", size=30, color=BLUE).move_to([3.8, 2.1, 0])
        top = words("la altura: $f(x, y) = y$", size=30, color=AMBER).move_to([3.8, 1.5, 0])
        self.play(m.FadeIn(title), m.FadeIn(space.floor(2)))
        self.play(m.FadeIn(road), m.FadeIn(path))
        self.play(m.FadeIn(top), m.FadeIn(curtain), m.FadeIn(rim))
        number = m.always_redraw(lambda: m.DecimalNumber(4 * (1 - math.cos(math.pi * far.get_value())), num_decimal_places=2,
                                                         font_size=60, color=GREEN).move_to([3.8, 0.6, 0]))
        tally = words("área hasta el momento", size=28, color=MUTED).move_to([3.8, 0.0, 0])
        self.play(m.FadeIn(number), m.FadeIn(tally))
        self.play(far.animate.set_value(1), run_time=4, rate_func=m.linear)
        self.play(space.turn.animate.set_value(110), run_time=2.6)
        self.wait(0.4)
        formula = tex(r"\int_c f\, ds = \int_0^\pi \underbrace{2\sin t}_{f}\; \underbrace{2\, dt}_{ds} = 8", size=42).move_to([3.8, -1.2, 0])
        self.play(m.FadeIn(formula))
        self.wait(1)
        unroll = words("al desenrollarla, el área es la misma", size=30, color=MUTED).move_to([3.8, -2.5, 0])
        self.play(m.FadeIn(unroll))
        self.play(bend.animate.set_value(0.001), space.turn.animate.set_value(90), run_time=3)
        end = words("Se suma la función por cada pedacito de longitud", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
