import math
import manimgx as m
from style import Piece, Plane, tex, words, MUTED, AMBER, GREEN, RED, INK


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-3.4, -0.4), unit=1.0)
        title = words("Soltar una mancha y un molinete en la corriente", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        self.play(m.FadeIn(title))
        faint = ("#1b3346", "#1c5a55", "#2f7a62")

        def scene(flow):
            arrows = plane.field(flow, 2.5, 2.5, step=0.5, stretch=0.42, colors=faint)
            self.play(m.FadeIn(arrows), run_time=0.8)
            return arrows

        spread = scene(lambda x, y: (x / 2, y / 2))
        rule = tex(r"F = \left(\tfrac{x}{2},\, \tfrac{y}{2}\right)", size=44).move_to([3.8, 1.9, 0])
        now = m.ValueTracker(0)

        def stain():
            g = math.exp(now.get_value() / 2)
            return m.Circle(radius=0.5 * g, color=AMBER, fill_color=AMBER, fill_opacity=0.4, stroke_width=3).move_to(plane.at(0.6 * g, 0.4 * g))

        blob = m.always_redraw(stain)
        grows = words("la mancha crece", size=32, color=AMBER).move_to([3.8, 0.9, 0])
        out = tex(r"\operatorname{div} F = \tfrac{1}{2} + \tfrac{1}{2} = 1", size=42, color=AMBER).move_to([3.8, 0.1, 0])
        self.play(m.FadeIn(rule), m.FadeIn(blob))
        self.play(now.animate.set_value(1.8), m.FadeIn(grows), run_time=2.8)
        self.play(m.FadeIn(out))
        self.wait(1)
        self.play(m.FadeOut(spread), m.FadeOut(blob), m.FadeOut(rule), m.FadeOut(grows), m.FadeOut(out), run_time=0.6)

        def wheel(place, spin):
            def draw():
                x, y = place(now.get_value())
                angle = spin * now.get_value()
                shape = m.VGroup(m.Circle(radius=0.42, color=INK, stroke_width=2.5).move_to(plane.at(x, y)))
                for k in range(4):
                    a = angle + k * math.pi / 2
                    shape.add(m.Line(plane.at(x, y), plane.at(x + 0.42 * math.cos(a), y + 0.42 * math.sin(a)),
                                     color=RED if k == 0 else INK, stroke_width=5))
                return shape.set_z_index(4)

            return m.always_redraw(draw)

        def act(flow, text, place, spin, long, notes, total):
            arrows = scene(flow)
            formula = tex(text, size=44).move_to([3.8, 1.9, 0])
            now.set_value(0)
            mill = wheel(place, spin)
            said = words(notes, size=30, color=MUTED).move_to([3.8, 0.9, 0])
            worth = tex(total, size=42, color=RED).move_to([3.8, 0.1, 0])
            self.play(m.FadeIn(formula), m.FadeIn(mill))
            self.play(now.animate.set_value(long), m.FadeIn(said), run_time=3.4, rate_func=m.linear)
            self.play(m.FadeIn(worth))
            self.wait(1)
            return arrows, formula, mill, said, worth

        first = act(lambda x, y: (-y, x), "F = (-y,\\, x)", lambda t: (1.5 * math.cos(t), 1.5 * math.sin(t)), 1, 2 * math.pi,
                    "el molinete da vueltas sobre sí mismo", r"\operatorname{rot} F = 1 - (-1) = 2")
        self.play(*[m.FadeOut(part) for part in first], run_time=0.6)
        act(lambda x, y: (0, x), "F = (0,\\, x)", lambda t: (1, -1.9 + t), 0.5, 3.6,
            "todo va en línea recta, y aun así gira", r"\operatorname{rot} F = 1 - 0 = 1")
        laws = m.VGroup(tex(r"\operatorname{div} F = P_x + Q_y", size=42, color=AMBER), tex(r"\operatorname{rot} F = Q_x - P_y", size=42, color=RED),
                        tex(r"\operatorname{rot}(\nabla f) = 0", size=42, color=GREEN)).arrange(m.DOWN, buff=0.35).move_to([3.8, -1.9, 0])
        self.play(m.LaggedStart(*[m.FadeIn(law) for law in laws], lag_ratio=0.4), run_time=1.6)
        end = words("Divergencia: cuánto sale. Rotacional: cuánto gira", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
