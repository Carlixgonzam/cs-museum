import manimgx as m
from style import Piece, Plane, tex, words, MUTED, DIM, BLUE, TEAL, AMBER, RED, GREEN


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-5.7, -2.5), unit=4.3)
        title = words("Una integral que se atasca", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(
            m.Line(plane.at(-0.08, 0), plane.at(1.2, 0), color=DIM, stroke_width=2),
            m.Line(plane.at(0, -0.08), plane.at(0, 1.15), color=DIM, stroke_width=2),
        )
        region = m.Polygon(plane.at(0, 0), plane.at(1, 1), plane.at(0, 1), color=BLUE, fill_color=BLUE, fill_opacity=0.25, stroke_width=3)
        slant = tex("y = x", size=32, color=BLUE).move_to(plane.at(0.6, 0.45))
        top = tex("y = 1", size=32, color=BLUE).move_to(plane.at(0.5, 1.07))
        problem = tex(r"\int_0^1 \! \int_x^1 e^{y^2} dy\, dx", size=50).move_to([3.7, 1.9, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(problem))
        self.play(m.FadeIn(region), m.FadeIn(slant), m.FadeIn(top))
        self.wait(0.6)

        x = m.ValueTracker(0.02)
        post = m.always_redraw(lambda: m.Polygon(
            plane.at(x.get_value() - 0.02, x.get_value()), plane.at(x.get_value() + 0.02, x.get_value()),
            plane.at(x.get_value() + 0.02, 1), plane.at(x.get_value() - 0.02, 1),
            color=RED, fill_color=RED, fill_opacity=0.8, stroke_width=1))
        upright = words("columnas: $y$ va de $x$ a $1$", size=32, color=RED).move_to([3.7, 0.8, 0])
        self.play(m.FadeIn(post), m.FadeIn(upright))
        self.play(x.animate.set_value(0.96), run_time=2.4)
        self.play(x.animate.set_value(0.35), run_time=1.4)
        stuck = words("$e^{y^2}$ no tiene primitiva elemental", size=28, color=MUTED).move_to([3.7, 0.2, 0])
        self.play(m.FadeIn(stuck))
        self.wait(1.4)
        self.play(m.FadeOut(post))

        y = m.ValueTracker(0.98)
        plank = m.always_redraw(lambda: m.Polygon(
            plane.at(0, y.get_value() - 0.02), plane.at(y.get_value(), y.get_value() - 0.02),
            plane.at(y.get_value(), y.get_value() + 0.02), plane.at(0, y.get_value() + 0.02),
            color=AMBER, fill_color=AMBER, fill_opacity=0.8, stroke_width=1))
        lying = words("filas: $x$ va de $0$ a $y$", size=32, color=AMBER).move_to([3.7, -0.55, 0])
        self.play(m.FadeIn(plank), m.FadeIn(lying))
        self.play(y.animate.set_value(0.04), run_time=2.4)
        self.play(y.animate.set_value(0.7), run_time=1.4)
        swapped = tex(r"\int_0^1 \! \int_0^y e^{y^2} dx\, dy", "=", r"\int_0^1 y\, e^{y^2} dy", size=40).move_to([3.7, -1.5, 0])
        swapped[2].set_color(TEAL)
        self.play(m.FadeIn(swapped[0]))
        self.wait(0.6)
        self.play(m.FadeIn(swapped[1]), m.FadeIn(swapped[2]))
        self.wait(0.8)
        result = tex(r"= \frac{e - 1}{2} \approx 0.859", size=44, color=GREEN).move_to([3.7, -2.75, 0])
        self.play(m.FadeIn(result))
        end = words("La misma región, descrita en el otro orden", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
