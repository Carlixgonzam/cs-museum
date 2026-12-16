import math
import manimgx as m
from style import Piece, Space, blend, tiles, tex, words, MUTED, DEEP, TEAL, GREEN, BLUE, AMBER, RED


class Room(Piece):
    def construct(self):
        space = Space(center=(-3.5, -0.4), unit=1.15, turn=28, tilt=24)
        title = words("¿Cuánta agua pasa por una ventana?", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        clock, tilt = m.ValueTracker(0), m.ValueTracker(0)
        lanes = [(x, z) for x in (-0.75, 0, 0.75) for z in (-0.75, 0, 0.75)]

        def stream(front):
            def draw():
                group = m.VGroup()
                a = tilt.get_value()
                for k, (x, z) in enumerate(lanes):
                    for j in range(4):
                        y = -2.6 + (1.3 * j + clock.get_value() + 0.37 * k) % 5.2
                        wall = -z * math.tan(a) if abs(math.cos(a)) > 0.05 else 0
                        if (y > wall) == front:
                            fade = min(1, (2.6 - abs(y)) / 0.4 + 0.1)
                            group.add(space.pointer((x, y - 0.22, z), (x, y + 0.22, z), blend(("#0c1a2a", BLUE), fade), 4))
                return group

            return draw

        behind, ahead = space.live(stream(False), 1), space.live(stream(True), 4)

        def normal():
            a = tilt.get_value()
            return 0, math.cos(a), math.sin(a)

        def window():
            a = tilt.get_value()
            corners = [(x, -s * math.sin(a), s * math.cos(a)) for x, s in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            return m.Polygon(*[space.at(c) for c in corners], color=AMBER, fill_color=AMBER, fill_opacity=0.3, stroke_width=4)

        pane = space.live(window, 2)
        arrow = space.live(lambda: space.pointer((0, 0, 0), [1.3 * c for c in normal()], RED, 8), 5)
        n_name = m.always_redraw(lambda: tex("n", size=38, color=RED).move_to(space.at([1.6 * c for c in normal()])))
        rule = tex(r"F = (0, 2, 0), \quad \text{área} = 4", size=40).move_to([3.8, 2.1, 0])
        number = m.always_redraw(lambda: m.DecimalNumber(8 * math.cos(tilt.get_value()), num_decimal_places=2, font_size=64, color=AMBER).move_to([3.8, 1.1, 0]))
        tally = words("flujo", size=30, color=MUTED).move_to([3.8, 0.5, 0])
        self.play(m.FadeIn(title), m.FadeIn(behind), m.FadeIn(ahead))
        self.play(m.FadeIn(pane), m.FadeIn(rule), clock.animate.set_value(1), run_time=1.4, rate_func=m.linear)
        self.play(m.FadeIn(arrow), m.FadeIn(n_name), m.FadeIn(number), m.FadeIn(tally), clock.animate.set_value(2), run_time=1.4, rate_func=m.linear)
        face = words("de frente: pasa todo", size=30, color=GREEN).move_to([3.8, -0.3, 0])
        self.play(m.FadeIn(face), clock.animate.set_value(3), run_time=1.4, rate_func=m.linear)
        self.play(tilt.animate.set_value(math.pi / 3), clock.animate.set_value(5), run_time=2.6, rate_func=m.linear)
        half = words("a 60 grados: pasa la mitad", size=30, color=MUTED).move_to([3.8, -0.85, 0])
        self.play(m.FadeIn(half), clock.animate.set_value(6), run_time=1.4, rate_func=m.linear)
        self.play(tilt.animate.set_value(math.pi / 2), clock.animate.set_value(7.4), run_time=1.8, rate_func=m.linear)
        none = words("de canto: no pasa nada", size=30, color=MUTED).move_to([3.8, -1.4, 0])
        self.play(m.FadeIn(none), clock.animate.set_value(8.4), run_time=1.4, rate_func=m.linear)
        self.play(*[m.FadeOut(part) for part in (pane, arrow, n_name, number, tally, behind, ahead, rule)], run_time=0.6)

        def bowl(u, v):
            return 1.5 * math.sin(v) * math.cos(u), 1.5 * math.cos(v), 1.5 * math.sin(v) * math.sin(u)

        faces = []
        for corners, _ in tiles(bowl, (0, 2 * math.pi), (0.001, math.pi / 2), (28, 8)):
            faces.append((corners, blend((DEEP, TEAL, GREEN, AMBER), max(sum(p[1] for p in corners) / 6, 0))))
        shell = space.solid(faces, opacity=0.92)
        spikes = [(u, v) for v in (0.35, 0.8, 1.25) for u in (0.4, 1.2, 2.0, 5.2, 6.0)]
        quills = space.live(lambda: m.VGroup(*[space.pointer(bowl(u, v), [1.4 * c for c in bowl(u, v)], RED, 4) for u, v in spikes]), 3)
        many = words("si es curva, cada pedacito tiene su normal", size=30, color=MUTED).move_to([3.8, 1.0, 0])
        self.play(m.FadeIn(shell), m.FadeIn(many))
        self.play(m.FadeIn(quills))
        law = tex(r"\iint_S F \cdot dS = \iint_S F \cdot n\; dS", size=46, color=GREEN).move_to([3.8, -2.5, 0])
        self.play(space.turn.animate.set_value(55), m.FadeIn(law), run_time=2.6)
        end = words("Solo cuenta la parte del campo que va en la dirección de la normal", size=34).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
