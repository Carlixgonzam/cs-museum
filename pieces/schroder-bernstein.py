import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, AMBER, GREEN

LENGTH = 10
LEFT = -5.0
TOP_Y = 1.2
LOW_Y = -1.2
CHAIN = [1, 1 / 2, 1 / 4, 1 / 8, 1 / 16]
STILL = [0.37, 0.7, 0.18]


def at(t, y):
    return [LEFT + LENGTH * t, y, 0]


class Room(Piece):
    def construct(self):
        title = words("Inyecciones en los dos sentidos dan una biyección", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        top = m.Line(at(0, TOP_Y), at(1, TOP_Y), color=INK, stroke_width=3)
        low = m.Line(at(0, LOW_Y), at(1, LOW_Y), color=INK, stroke_width=3)
        top_end = m.Dot(at(1, TOP_Y), radius=0.08, color=INK)
        low_end = m.Circle(radius=0.08, color=INK, stroke_width=3).move_to(at(1, LOW_Y))
        top_name = tex(r"[0, 1]", size=40).next_to(top, m.LEFT, buff=0.35)
        low_name = tex(r"[0, 1)", size=40).next_to(low, m.LEFT, buff=0.35)
        ticks = m.VGroup()
        for t, name in [(0, "0"), (1 / 4, "1/4"), (1 / 2, "1/2"), (1, "1")]:
            ticks.add(tex(name, size=30, color=MUTED).next_to(at(t, LOW_Y), m.DOWN, buff=0.25))
        self.play(m.FadeIn(title))
        self.play(m.Create(top), m.Create(low), m.FadeIn(top_end), m.Create(low_end), m.Write(top_name), m.Write(low_name), m.FadeIn(ticks))
        self.wait(1)

        halve = tex(r"x \mapsto x/2", size=36, color=BLUE).move_to([0, 2.2, 0])
        arrows = m.VGroup(*[
            m.Arrow(at(t, TOP_Y), at(t / 2, LOW_Y), buff=0.12, color=BLUE, stroke_width=3, max_tip_length_to_length_ratio=0.08)
            for t in [1, 0.8, 0.5]
        ])
        self.play(m.Write(halve), *[m.GrowArrow(a) for a in arrows])
        self.wait(1.2)
        self.play(m.FadeOut(arrows), m.FadeOut(halve))

        include = tex(r"x \mapsto x", size=36, color=TEAL).move_to([0, 2.2, 0])
        ups = m.VGroup(*[
            m.Arrow(at(t, LOW_Y), at(t, TOP_Y), buff=0.12, color=TEAL, stroke_width=3, max_tip_length_to_length_ratio=0.08)
            for t in [0.3, 0.6, 0.9]
        ])
        self.play(m.Write(include), *[m.GrowArrow(a) for a in ups])
        self.wait(1.2)
        self.play(m.FadeOut(ups), m.FadeOut(include))

        question = words("¿Y una biyección? Solo hay que mover una cadena", size=34).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, question))
        chain = m.VGroup(*[m.Dot(at(t, TOP_Y), radius=0.09, color=AMBER) for t in CHAIN])
        self.play(m.FadeIn(chain))
        hops = m.VGroup(*[
            m.Arrow(at(t, TOP_Y), at(t / 2, LOW_Y), buff=0.12, color=AMBER, stroke_width=3, max_tip_length_to_length_ratio=0.08)
            for t in CHAIN
        ])
        self.play(m.LaggedStart(*[m.GrowArrow(h) for h in hops], lag_ratio=0.3), run_time=2.4)
        self.wait(0.8)
        stay = m.VGroup(*[
            m.Arrow(at(t, TOP_Y), at(t, LOW_Y), buff=0.12, color=GREEN, stroke_width=3, max_tip_length_to_length_ratio=0.08)
            for t in STILL
        ])
        rest = words("el resto se queda quieto", size=32, color=GREEN).to_edge(m.DOWN, buff=1.0)
        self.play(*[m.GrowArrow(s) for s in stay], m.FadeIn(rest))
        self.wait(1.5)

        end = words("$[0,1]$ y $[0,1)$ tienen el mismo tamaño", size=36).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, end))
        self.wait(3)
