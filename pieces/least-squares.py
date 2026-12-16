import manimgx as m
from style import Piece, Plane, tex, words, MUTED, DIM, BLUE, AMBER, RED, GREEN

POINTS = [(1, 1), (2, 2), (3, 2)]


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-5.6, -2.5), unit=1.55)
        slope = m.ValueTracker(0)
        height = m.ValueTracker(1)
        title = words("Ninguna recta pasa por los tres puntos", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(
            m.Line(plane.at(-0.3, 0), plane.at(4, 0), color=DIM, stroke_width=2),
            m.Line(plane.at(0, -0.3), plane.at(0, 3.2), color=DIM, stroke_width=2),
        )
        dots = m.VGroup(*[m.Dot(plane.at(*p), radius=0.11, color=AMBER) for p in POINTS]).set_z_index(4)

        def on_line(x):
            return slope.get_value() * x + height.get_value()

        def error():
            return sum((y - on_line(x)) ** 2 for x, y in POINTS)

        line = m.always_redraw(lambda: m.Line(plane.at(0, on_line(0)), plane.at(3.35, on_line(3.35)), color=BLUE, stroke_width=5).set_z_index(3))

        def squares():
            group = m.VGroup()
            for x, y in POINTS:
                gap = y - on_line(x)
                side = max(abs(gap), 0.001)
                square = m.Square(side_length=side * plane.unit, color=RED, fill_color=RED, fill_opacity=0.35, stroke_width=2)
                group.add(square.move_to(plane.at(x + side / 2, (y + on_line(x)) / 2)))
            return group

        gaps = m.always_redraw(squares)
        self.play(m.FadeIn(title), m.FadeIn(axes))
        self.play(m.LaggedStart(*[m.GrowFromCenter(d) for d in dots], lag_ratio=0.3))
        self.play(m.FadeIn(line))
        self.play(m.FadeIn(gaps))
        meaning = words("cada cuadrado es un error al cuadrado", size=30, color=RED).move_to([3.8, 1.9, 0])
        label = words("área total", size=32, color=MUTED).move_to([3.8, 1.0, 0])
        total = m.always_redraw(lambda: m.DecimalNumber(error(), num_decimal_places=2, font_size=66, color=RED).move_to([3.8, 0.2, 0]))
        self.play(m.FadeIn(meaning))
        self.play(m.FadeIn(label), m.FadeIn(total))
        self.wait(1.4)
        self.play(slope.animate.set_value(1), height.animate.set_value(0), run_time=2.4)
        self.wait(1.2)
        self.play(slope.animate.set_value(0.5), height.animate.set_value(2 / 3), run_time=2.4)
        self.wait(0.8)
        best = tex(r"y = \tfrac{1}{2}\,x + \tfrac{2}{3}", size=46, color=BLUE).move_to([3.8, -1.0, 0])
        normal = tex(r"A^t A\, x = A^t b", size=46, color=GREEN).move_to([3.8, -2.1, 0])
        end = words("La mejor recta es la que deja menos área", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end), m.FadeIn(best))
        self.wait(1)
        self.play(m.FadeIn(normal))
        self.wait(3)
