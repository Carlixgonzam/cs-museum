import manimgx as m
from style import Piece, tex, words, MUTED, BLUE, GREEN, RED, AMBER, INK

LEFT, GROUND, WIDE, TALL = -6.3, -0.75, 0.72, 0.38
TANK, FLOOR, LITER = -1.15, -2.9, 0.34


def at(t, r):
    return [LEFT + WIDE * t, GROUND + TALL * r, 0]


def rate(t):
    return 6 - 2 * t


def water(t):
    return 2 + 6 * t - t * t


class Room(Piece):
    def construct(self):
        title = words("Cuánta agua entró, si se sabe a qué ritmo", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(m.Line(at(0, 0), at(5.4, 0), color=MUTED, stroke_width=2), m.Line(at(0, -4.4), at(0, 6.6), color=MUTED, stroke_width=2))
        for value in (3, 5):
            axes.add(tex(str(value), size=26, color=MUTED).move_to([at(value, 0)[0] + (0.0 if value == 5 else -0.12), GROUND + (0.26 if value == 5 else -0.26), 0]))
        axes.add(tex("6", size=26, color=MUTED).move_to([LEFT - 0.22, at(0, 6)[1], 0]))
        line = m.Line(at(0, 6), at(5, -4), color=INK, stroke_width=5).set_z_index(4)
        wall = m.VMobject(color=MUTED, stroke_width=5).set_points_as_corners([[TANK - 0.6, FLOOR + 12 * LITER, 0], [TANK - 0.6, FLOOR, 0], [TANK + 0.6, FLOOR, 0], [TANK + 0.6, FLOOR + 12 * LITER, 0]]).set_z_index(4)
        t = m.ValueTracker(0)
        now = t.get_value

        def filled():
            top = FLOOR + water(now()) * LITER
            return m.Polygon([TANK - 0.57, FLOOR, 0], [TANK + 0.57, FLOOR, 0], [TANK + 0.57, top, 0], [TANK - 0.57, top, 0], color=BLUE, fill_color=BLUE, fill_opacity=0.65, stroke_width=0)

        def shade():
            group = m.VGroup()
            first = min(now(), 3)
            if first > 0.01:
                group.add(m.Polygon(at(0, 0), at(0, 6), at(first, rate(first)), at(first, 0), color=GREEN, fill_color=GREEN, fill_opacity=0.5, stroke_width=0))
            if now() > 3.01:
                group.add(m.Polygon(at(3, 0), at(now(), rate(now())), at(now(), 0), color=RED, fill_color=RED, fill_opacity=0.5, stroke_width=0))
            return group

        tank = m.always_redraw(filled)
        level = m.always_redraw(lambda: tex(f"{water(now()):.1f}", size=36).move_to([TANK, FLOOR + 0.3, 0]).set_z_index(6))
        ritmo = words("litros por minuto", size=26, color=MUTED).move_to([LEFT + 1.65, at(0, 6.9)[1], 0])
        litros = words("litros", size=26, color=MUTED).move_to([TANK, at(0, 6.9)[1], 0])
        rule = tex("r(t) = 6 - 2t", size=46).move_to([3.9, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(line), m.FadeIn(wall), m.FadeIn(tank), m.FadeIn(level), m.FadeIn(ritmo), m.FadeIn(litros), m.FadeIn(rule))
        self.wait(0.7)
        area = m.always_redraw(shade)
        self.add(area)
        dot = m.always_redraw(lambda: m.Dot(at(now(), rate(now())), radius=0.1, color=AMBER).set_z_index(6))
        self.play(m.FadeIn(dot), run_time=0.4)
        enter = words("entran 9 litros", size=30, color=GREEN).move_to([2.5, 1.3, 0])
        leave = words("salen 4 litros", size=30, color=RED).move_to([5.3, 1.3, 0])
        self.play(t.animate.set_value(3), run_time=2.8, rate_func=m.linear)
        self.play(m.FadeIn(enter), run_time=0.5)
        self.wait(0.3)
        self.play(t.animate.set_value(5), run_time=2.2, rate_func=m.linear)
        self.play(m.FadeIn(leave), run_time=0.5)
        self.wait(0.6)
        family = tex(r"\int (6 - 2t)\, dt = 6t - t^2 + C", size=42, color=BLUE).move_to([3.9, 0.35, 0])
        many = words("indefinida: una familia de funciones", size=28, color=MUTED).move_to([3.9, -0.35, 0])
        self.play(m.FadeIn(family), m.FadeIn(many))
        self.wait(0.8)
        single = tex(r"\int_0^5 (6 - 2t)\, dt = 30 - 25 = 5", size=42, color=AMBER).move_to([3.9, -1.3, 0])
        number = words("definida: un número, el cambio total", size=28, color=MUTED).move_to([3.9, -2.15, 0])
        self.play(m.FadeIn(single), m.FadeIn(number))
        self.wait(0.8)
        check = words("había 2 litros y quedan $2 + 5 = 7$", size=30).move_to([3.9, -2.95, 0])
        self.play(m.FadeIn(check))
        self.wait(1)
        end = words("Al integrar una razón de cambio se obtiene el cambio total", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
