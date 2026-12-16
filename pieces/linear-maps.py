import manimgx as m
from style import Piece, Plane, tex, words, MUTED, BLUE, TEAL, AMBER, RED, GREEN

FLAT = ((1, 1), (0.5, 0.5))


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-3.1, -0.4), unit=0.8)
        title = words("Una transformación que aplasta el plano", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        rule = tex(r"T(x, y) = \left(x + y,\ \tfrac{x + y}{2}\right)", size=40).move_to([3.9, 2.0, 0])
        grid = plane.grid(2, color=BLUE)
        self.play(m.FadeIn(title), m.Create(grid))
        self.play(m.FadeIn(rule))

        spots = [(x, y) for x in range(-2, 3) for y in range(-2, 3)]
        lost = [p for p in spots if p[0] + p[1] == 0 and p != (0, 0)]
        kept = [p for p in spots if p[0] + p[1] != 0]
        lost_dots = m.VGroup(*[m.Dot(plane.at(*p), radius=0.1, color=RED) for p in lost]).set_z_index(3)
        kept_dots = m.VGroup(*[m.Dot(plane.at(*p), radius=0.07, color=TEAL) for p in kept]).set_z_index(2)
        kernel = m.Line(plane.at(-2.5, 2.5), plane.at(2.5, -2.5), color=RED, stroke_width=4).set_z_index(2)
        self.play(m.FadeIn(kept_dots), m.FadeIn(lost_dots))
        self.play(m.Create(kernel))
        watch = words("los puntos rojos cumplen $x + y = 0$", size=30, color=RED).move_to([3.9, 1.0, 0])
        self.play(m.FadeIn(watch))
        self.wait(1.4)

        def moved(p):
            total = p[0] + p[1]
            return plane.at(total * FLAT[0][0], total * FLAT[1][0])

        zero = m.Dot(plane.at(0, 0), radius=0.13, color=RED).set_z_index(4)
        self.play(
            m.Transform(grid, plane.grid(2, matrix=FLAT, color=BLUE)),
            *[d.animate.move_to(moved(p)) for d, p in zip(kept_dots, kept)],
            *[d.animate.move_to(plane.at(0, 0)) for d in lost_dots],
            kernel.animate.put_start_and_end_on(plane.at(-0.001, 0.001), plane.at(0.001, -0.001)),
            run_time=3,
        )
        self.add(zero)
        self.remove(kernel)
        image = m.Line(plane.at(-4.4, -2.2), plane.at(4.4, 2.2), color=GREEN, stroke_width=4)
        self.play(m.Create(image))
        self.wait(0.8)
        first = words("núcleo: la recta que cayó en cero, dimensión 1", size=28, color=RED).move_to([3.9, 1.0, 0])
        second = words("imagen: la recta que quedó, dimensión 1", size=28, color=GREEN).move_to([3.9, 0.3, 0])
        self.play(m.FadeOut(watch), m.FadeIn(first))
        self.play(m.FadeIn(second))
        self.wait(1.2)
        count = tex("1", "+", "1", "= 2", size=60).move_to([3.9, -1.2, 0])
        count[0].set_color(RED)
        count[2].set_color(GREEN)
        self.play(m.FadeIn(count))
        self.wait(0.8)
        end = words("Núcleo más imagen: la dimensión de partida", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
