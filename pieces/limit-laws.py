import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

MIDDLE, CENTER, WIDE, TALL = -3.5, -0.5, 2.9, 2.5


class Room(Piece):
    def construct(self):
        title = words("Dos salidas cuando no basta con reemplazar", size=36, color=MUTED).to_edge(m.UP, buff=0.5)

        def at(x, y):
            return [-5.9 + 1.05 * x, -2.7 + 0.62 * y, 0]

        axes = m.VGroup(m.Line(at(-0.4, 0), at(4.9, 0), color=MUTED, stroke_width=2), m.Line(at(0, -0.4), at(0, 8.2), color=MUTED, stroke_width=2),
                        tex("3", size=30, color=MUTED).move_to(at(3, -0.5)), tex("6", size=30, color=MUTED).move_to(at(-0.3, 6)))
        line = m.Line(at(-0.4, 2.6), at(4.9, 7.9), color=BLUE, stroke_width=6).set_z_index(2)
        hole = m.Circle(radius=0.13, color=BLUE, stroke_width=4, fill_color="#000000", fill_opacity=1).move_to(at(3, 6)).set_z_index(4)
        guides = m.VGroup(m.DashedLine(at(3, 0), at(3, 5.8), color=DIM, stroke_width=2), m.DashedLine(at(0, 6), at(2.85, 6), color=DIM, stroke_width=2))
        ask = tex(r"\lim_{x \to 3} \frac{x^2 - 9}{x - 3}", size=46).move_to([3.8, 1.8, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(ask))
        self.play(m.Create(line), m.FadeIn(hole), m.FadeIn(guides))
        way = words("primera salida: simplificar", size=30, color=GREEN).move_to([3.8, 0.85, 0])
        steps = tex(r"\frac{(x - 3)(x + 3)}{x - 3} = x + 3", size=44).move_to([3.8, -0.05, 0])
        fine = words("se puede, porque $x$ nunca llega a ser 3", size=28, color=MUTED).move_to([3.8, -0.85, 0])
        self.play(m.FadeIn(way))
        self.play(m.FadeIn(steps))
        self.play(m.FadeIn(fine))
        done = tex(r"\lim_{x \to 3}\,(x + 3) = 6", size=46, color=GREEN).move_to([3.8, -1.75, 0])
        full = m.Dot(at(3, 6), radius=0.12, color=GREEN).set_z_index(5)
        self.play(m.FadeIn(done), m.FadeIn(full))
        self.wait(1.2)
        self.play(*[m.FadeOut(part) for part in (axes, line, hole, guides, full, ask, way, steps, fine, done)], run_time=0.7)

        frame = m.VGroup(m.Line([MIDDLE - WIDE, CENTER, 0], [MIDDLE + WIDE, CENTER, 0], color=MUTED, stroke_width=2), m.Line([MIDDLE, CENTER - TALL, 0], [MIDDLE, CENTER + TALL, 0], color=MUTED, stroke_width=2))
        zoom = m.ValueTracker(0)

        def window():
            return 0.5 * 10 ** (-zoom.get_value())

        def spot(u, v):
            return [MIDDLE + WIDE * u, CENTER + TALL * v, 0]

        def wall(sign):
            return m.VMobject(color=AMBER, stroke_width=4).set_points_as_corners([spot(-1 + k / 40, sign * (-1 + k / 40) ** 2) for k in range(81)])

        def wave():
            w = window()
            group = m.VGroup()
            for side in (-1, 1):
                points = []
                for k in range(1601):
                    turn = 1 / w + (14 / w) * (k / 1600) ** 1.6
                    u = 1 / (turn * w)
                    points.append(spot(side * u, side * u * u * math.sin(turn)))
                group.add(m.VMobject(color=BLUE, stroke_width=3).set_points_as_corners(points))
            return group

        walls = m.VGroup(wall(1), wall(-1)).set_z_index(3)
        busy = m.always_redraw(wave)
        second = tex(r"\lim_{x \to 0}\, x^2 \sin\frac{1}{x}", size=46, color=BLUE).move_to([3.8, 1.8, 0])
        swings = words("cerca de 0 oscila sin parar: nada que simplificar", size=27, color=MUTED).move_to([3.8, 0.95, 0])
        self.play(m.FadeIn(frame), m.FadeIn(busy), m.FadeIn(second))
        self.play(m.FadeIn(swings))
        other = words("segunda salida: encerrarla entre dos", size=30, color=AMBER).move_to([3.8, 0.2, 0])
        fence = tex(r"-x^2 \le x^2 \sin\frac{1}{x} \le x^2", size=44, color=AMBER).move_to([3.8, -0.6, 0])
        self.play(m.FadeIn(other), m.Create(walls), run_time=1.2)
        self.play(m.FadeIn(fence))
        scale = m.always_redraw(lambda: m.VGroup(words("alto de la ventana:", size=28, color=MUTED), m.DecimalNumber(2 * window() ** 2, num_decimal_places=5, font_size=36, color=MUTED)
                                                 ).arrange(m.RIGHT, buff=0.2).move_to([3.8, -1.5, 0]))
        self.play(m.FadeIn(scale))
        self.play(zoom.animate.set_value(1), run_time=3.5)
        zero = words("las dos paredes llegan a 0 y la arrastran", size=28, color=GREEN).move_to([3.8, -2.3, 0])
        self.play(m.FadeIn(zero))
        self.wait(1)
        end = words("Si no se puede simplificar, se encierra entre dos funciones con el mismo límite", size=32).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
