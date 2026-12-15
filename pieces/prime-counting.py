import math
import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, AMBER, GREEN

LIMIT = 100


def is_prime(n):
    return n > 1 and all(n % k for k in range(2, int(n ** 0.5) + 1))


class Room(Piece):
    def construct(self):
        title = words("$\\pi(x)$: cuántos primos hay hasta $x$", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        axes = m.Axes(
            x_range=[0, LIMIT, 20], y_range=[0, 30, 10], x_length=10, y_length=5,
            axis_config={"color": DIM, "include_numbers": True, "font_size": 26},
        ).move_to(m.DOWN * 0.4)
        self.play(m.FadeIn(title))
        self.play(m.Create(axes))

        count = 0
        points = [axes.c2p(0, 0)]
        for n in range(1, LIMIT + 1):
            if is_prime(n):
                points.append(axes.c2p(n, count))
                count += 1
            points.append(axes.c2p(n, count))
        stairs = m.VMobject(color=BLUE, stroke_width=4).set_points_as_corners(points)
        self.play(m.Create(stairs), run_time=4, rate_func=m.linear)
        label = tex(r"\pi(100) = 25", size=40, color=BLUE).move_to(axes.c2p(80, 28))
        self.play(m.Write(label))
        self.wait(2)

        guess = axes.plot(lambda x: x / math.log(x), x_range=[2.5, LIMIT], color=AMBER, stroke_width=3)
        guess_label = tex(r"\frac{x}{\ln x}", size=40, color=AMBER).move_to(axes.c2p(88, 16))
        self.play(m.Create(guess), m.FadeIn(guess_label))
        self.wait(2.5)
        end = words("Teorema de los números primos: $\\pi(x) \\sim x / \\ln x$", size=34).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, end))
        self.wait(4)
