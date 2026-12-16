import math
import manimgx as m
from style import Piece, Space, tiles, tex, words, MUTED, DEEP, TEAL, GREEN, BLUE, AMBER, RED, INK

EDGE = 6.6


class Room(Piece):
    def construct(self):
        title = words("Una trompeta que no se acaba", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        space = Space(center=(-7.0, 1.0), unit=1.0, turn=14, tilt=12)
        far = m.ValueTracker(1.6)

        def stop():
            return min(far.get_value(), EDGE)

        def horn():
            end = stop()
            rings = max(round(5 * (end - 1)), 2)
            skin = tiles(lambda a, s: (math.cos(a) / s, s, math.sin(a) / s), (0, 2 * math.pi), (1, end), (28, rings), (DEEP, TEAL, GREEN), span=(-1, 1))
            return space.stack(skin, opacity=0.95)

        def flat(x, y):
            return [space.at((0, x, 0))[0], -2.5 + y * 1.5, 0]

        def shade():
            end = stop()
            rim = [1 + (end - 1) * k / 60 for k in range(61)]
            return m.Polygon(flat(1, 0), *[flat(s, 1 / s) for s in rim], flat(end, 0), color=BLUE, fill_color=BLUE, fill_opacity=0.6, stroke_width=2)

        trumpet = space.live(horn, 1)
        profile = m.always_redraw(shade)
        ground = m.Line(flat(0.7, 0), flat(EDGE + 0.2, 0), color=MUTED, stroke_width=2)
        start = tex("1", size=32, color=MUTED).next_to(flat(1, 0), m.DOWN, buff=0.15)
        reach = m.always_redraw(lambda: tex("b" if far.get_value() <= EDGE else r"\cdots\, b", size=32, color=AMBER).next_to(flat(stop(), 0), m.DOWN, buff=0.15))
        rule = tex("y = 1/x, \\quad x \\ge 1", size=42).move_to([3.8, 2.3, 0])
        self.play(m.FadeIn(title), m.FadeIn(ground), m.FadeIn(start), m.FadeIn(rule))
        self.play(m.FadeIn(trumpet), m.FadeIn(profile), m.FadeIn(reach))

        edge = m.VGroup(tex("b =", size=44, color=AMBER).move_to([3.0, 1.6, 0]))
        count = m.always_redraw(lambda: m.DecimalNumber(far.get_value(), num_decimal_places=0, font_size=44, color=AMBER, group_with_commas=False)
                                .move_to([3.45, 1.6, 0], aligned_edge=m.LEFT))
        solid = words("volumen de la trompeta", size=30, color=GREEN).move_to([3.8, 0.85, 0])
        volume = m.always_redraw(lambda: m.DecimalNumber(math.pi * (1 - 1 / far.get_value()), num_decimal_places=3, font_size=56, color=GREEN).move_to([3.8, 0.25, 0]))
        sheet = words("área bajo la curva", size=30, color=BLUE).move_to([3.8, -0.5, 0])
        area = m.always_redraw(lambda: m.DecimalNumber(math.log(far.get_value()), num_decimal_places=3, font_size=56, color=BLUE).move_to([3.8, -1.1, 0]))
        self.play(*[m.FadeIn(part) for part in (edge, count, solid, volume, sheet, area)])
        self.play(far.animate.set_value(EDGE), run_time=4, rate_func=m.linear)
        power = m.ValueTracker(math.log(EDGE))
        far.add_updater(lambda mob: mob.set_value(math.exp(power.get_value())))
        self.add(far)
        self.play(power.animate.set_value(math.log(100000)), run_time=5, rate_func=m.linear)
        far.clear_updaters()
        self.wait(0.6)
        one = tex(r"\pi \int_1^\infty \frac{dx}{x^2} = \pi", size=42, color=GREEN).move_to([2.3, -2.5, 0])
        two = tex(r"\int_1^\infty \frac{dx}{x} = \infty", size=42, color=BLUE).move_to([5.3, -2.5, 0])
        self.play(m.FadeIn(one))
        self.play(m.FadeIn(two))
        self.wait(0.6)
        end = words("Se integra hasta $b$ y se mira qué pasa cuando $b$ crece", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
