import math
import manimgx as m
from style import Piece, Plane, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-4.1, -2.0), unit=1.25)
        title = words("Números que viven en un plano", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        low, high, floor, top = -2, 3, -1, 3

        def inside(p, way):
            first, last = -20, 20
            for spot, step, least, most in ((p[0], way[0], low, high), (p[1], way[1], floor, top)):
                if abs(step) < 1e-9:
                    if not least - 1e-9 <= spot <= most + 1e-9:
                        return None
                    continue
                near, far = sorted(((least - spot) / step, (most - spot) / step))
                first, last = max(first, near), min(last, far)
            return (first, last) if last - first > 1e-6 else None

        def net(z, color, width):
            a, b = z
            lines = m.VGroup()
            for k in range(-6, 7):
                for p, way in (((a * k, b * k), (-b, a)), ((-b * k, a * k), (a, b))):
                    part = inside(p, way)
                    if part:
                        lines.add(m.Line(*[plane.at(p[0] + t * way[0], p[1] + t * way[1]) for t in part], color=color, stroke_width=width))
            return lines

        still = net((1, 0), DIM, 1.5)
        axes = m.VGroup(m.Line(plane.at(low, 0), plane.at(high, 0), color=MUTED, stroke_width=3), m.Line(plane.at(0, floor), plane.at(0, top), color=MUTED, stroke_width=3),
                        tex("1", size=32, color=MUTED).move_to(plane.at(1.0, -0.22)), tex("i", size=32, color=MUTED).move_to(plane.at(-0.2, 1.0)))
        self.play(m.FadeIn(title), m.FadeIn(still), m.FadeIn(axes))

        def ray(x, y, color, start=(0, 0)):
            return plane.arrow(x, y, color, start=start, width=7).set_z_index(4)

        z, w = ray(2, 1, AMBER), ray(1, 1, BLUE)
        z_name = tex("z = 2 + i", size=34, color=AMBER).move_to(plane.at(2.35, 0.65)).set_z_index(6)
        w_name = tex("w = 1 + i", size=34, color=BLUE).move_to(plane.at(0.72, 1.35)).set_z_index(6)
        self.play(m.GrowArrow(z), m.FadeIn(z_name))
        self.play(m.GrowArrow(w), m.FadeIn(w_name))
        plus = tex("z + w = 3 + 2i", size=44, color=GREEN).move_to([3.8, 2.1, 0])
        note = words("se suman como vectores", size=30, color=MUTED).move_to([3.8, 1.5, 0])
        slid, sum_ray = ray(3, 2, BLUE, start=(2, 1)), ray(3, 2, GREEN)
        self.play(m.TransformFromCopy(w, slid), m.FadeIn(note), run_time=1.2)
        self.play(m.GrowArrow(sum_ray), m.FadeIn(plus))
        self.wait(0.8)
        self.play(m.FadeOut(slid), m.FadeOut(sum_ray), m.FadeOut(z_name), m.FadeOut(w_name))

        times = tex("(2 + i)(1 + i)", "= 2 + 2i + i +", "i^2", size=42).move_to([3.8, 0.5, 0])
        times[2].set_color(RED)
        square = tex("i^2 = -1", size=42, color=RED).move_to([3.8, -0.25, 0])
        result = tex("zw = 1 + 3i", size=46, color=GREEN).move_to([3.8, -1.0, 0])
        self.play(m.FadeIn(times))
        self.play(m.FadeIn(square))
        self.play(m.FadeIn(result))
        share = m.ValueTracker(0)

        def factor():
            s = share.get_value()
            size, angle = 5 ** (s / 2), s * math.atan2(1, 2)
            return size * math.cos(angle), size * math.sin(angle)

        def carried(x, y, color):
            def draw():
                a, b = factor()
                return ray(a * x - b * y, b * x + a * y, color)

            return m.always_redraw(draw)

        moving = m.always_redraw(lambda: net(factor(), "#2f7a62", 2.5))
        unit, turned = carried(1, 0, INK), carried(1, 1, GREEN)
        why = words("multiplicar por $z$ gira y estira todo el plano", size=28, color=MUTED).move_to([3.8, -1.75, 0])
        self.play(m.FadeIn(moving), m.FadeIn(unit), m.FadeIn(turned), m.FadeIn(why))
        self.play(share.animate.set_value(1), run_time=3.2)
        spot = tex("zw", size=38, color=GREEN).move_to(plane.at(1.4, 2.85)).set_z_index(6)
        self.play(m.FadeIn(spot))
        law = tex(r"\lvert zw \rvert = \lvert z \rvert \lvert w \rvert = \sqrt{5}\,\sqrt{2} = \sqrt{10}", size=40).move_to([3.8, -2.7, 0])
        self.play(m.FadeIn(law))
        self.wait(1)
        end = words("Al multiplicar, los tamaños se multiplican y los ángulos se suman", size=34).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
