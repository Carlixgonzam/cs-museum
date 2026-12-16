import math
import manimgx as m
from style import Piece, Plane, tex, words, MUTED, DIM, BLUE, TEAL, AMBER, GREEN, RED


def c(t):
    return t - math.sin(t), 1 - math.cos(t)


def broken(n):
    return [c(2 * math.pi * k / n) for k in range(n + 1)]


def total(points):
    return sum(math.dist(p, q) for p, q in zip(points, points[1:]))


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-6.4, -0.2), unit=0.88)
        title = words("El camino que deja un punto de una rueda", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        floor = m.Line(plane.at(-0.4, 0), plane.at(6.9, 0), color=DIM, stroke_width=3)
        now = m.ValueTracker(0.001)
        wheel = m.always_redraw(lambda: m.Circle(radius=0.88, color=MUTED, stroke_width=3).move_to(plane.at(now.get_value(), 1)))
        hub = m.always_redraw(lambda: m.Dot(plane.at(now.get_value(), 1), radius=0.05, color=MUTED))
        trail = m.always_redraw(lambda: m.VMobject(color=BLUE, stroke_width=6).set_points_as_corners(
            [plane.at(*c(now.get_value() * k / 80)) for k in range(81)]))
        spot = m.always_redraw(lambda: m.Dot(plane.at(*c(now.get_value())), radius=0.1, color=AMBER).set_z_index(5))

        def pull():
            t = now.get_value()
            x, y = c(t)
            return plane.arrow(x + 0.8 * math.sin(t), y + 0.8 * math.cos(t), RED, start=(x, y), width=5).set_z_index(4)

        force = m.always_redraw(pull)
        path = tex(r"c(t) = (t - \sin t,\; 1 - \cos t)", size=40, color=BLUE).move_to([4.0, 2.1, 0])
        bend = tex(r"c''(t) = (\sin t,\; \cos t)", size=40, color=RED).move_to([4.0, 1.35, 0])
        toward = words("la aceleración apunta al centro de la rueda", size=28, color=MUTED).move_to([4.0, 0.75, 0])
        self.play(m.FadeIn(title), m.FadeIn(floor), m.FadeIn(path))
        self.play(m.FadeIn(wheel), m.FadeIn(hub), m.FadeIn(trail), m.FadeIn(spot), m.FadeIn(force))
        self.play(m.FadeIn(bend), m.FadeIn(toward), now.animate.set_value(2 * math.pi), run_time=5, rate_func=m.linear)
        self.wait(0.4)
        self.play(m.FadeOut(m.VGroup(bend, toward)), m.FadeOut(wheel), m.FadeOut(hub), m.FadeOut(force), m.FadeOut(spot))

        ask = words("¿Cuánto mide ese camino?", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(ask))
        shown = None
        for n in (2, 4, 8, 32):
            points = broken(n)
            chain = m.VGroup(m.VMobject(color=AMBER, stroke_width=4).set_points_as_corners([plane.at(*p) for p in points]),
                             *([m.Dot(plane.at(*p), radius=0.05, color=AMBER) for p in points] if n < 32 else []))
            count = words(f"{n} segmentos", size=32, color=MUTED).move_to([4.0, 1.2, 0])
            size = m.DecimalNumber(total(points), num_decimal_places=3, font_size=60, color=AMBER).move_to([4.0, 0.5, 0])
            group = m.VGroup(chain, count, size)
            if shown:
                self.play(m.FadeOut(shown), run_time=0.3)
            self.play(m.FadeIn(group), run_time=0.6)
            self.wait(0.7)
            shown = group

        points = broken(64)
        rope = m.VMobject(color=AMBER, stroke_width=6).set_points_as_corners([plane.at(*p) for p in points])
        laid = [0]
        for p, q in zip(points, points[1:]):
            laid.append(laid[-1] + math.dist(p, q))
        straight = m.VMobject(color=AMBER, stroke_width=6).set_points_as_corners([plane.at(s, -1.6) for s in laid])
        ticks = m.VGroup(*[m.Line(plane.at(k, -1.75), plane.at(k, -1.9), color=MUTED, stroke_width=2) for k in range(9)],
                         *[tex(str(k), size=26, color=MUTED).move_to(plane.at(k, -2.2)) for k in range(9)])
        self.add(rope)
        self.play(m.FadeOut(shown), m.Transform(rope, straight), m.FadeIn(ticks), run_time=2.2)
        speed = tex(r"\lVert c'(t) \rVert = 2 \sin \tfrac{t}{2}", size=40).move_to([4.2, 1.0, 0])
        whole = tex(r"\int_0^{2\pi} 2 \sin \tfrac{t}{2}\, dt = 8", size=44, color=GREEN).move_to([4.2, 0.0, 0])
        self.play(m.FadeIn(speed))
        self.play(m.FadeIn(whole))
        end = words("La longitud es la integral de la rapidez", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(ask), m.FadeIn(end))
        self.wait(3)
