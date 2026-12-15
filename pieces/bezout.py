import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, RED, AMBER, GREEN


class Room(Piece):
    def construct(self):
        title = words("Saltos de 12 hacia adelante y de 20 hacia atrás", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        line = m.NumberLine(x_range=[0, 28, 1], length=12, color=DIM, tick_size=0.06).shift(m.DOWN * 0.6)
        labels = m.VGroup(*[tex(str(k), size=26, color=MUTED).next_to(line.n2p(k), m.DOWN, buff=0.25) for k in range(0, 29, 4)])
        self.play(m.FadeIn(title))
        self.play(m.Create(line), m.FadeIn(labels))
        self.wait(0.5)

        frog = m.Dot(line.n2p(0), radius=0.12, color=AMBER)
        self.play(m.FadeIn(frog, scale=0.5))
        jumps = [(0, 12, BLUE, -1), (12, 24, BLUE, -1), (24, 4, RED, 1)]
        arcs = m.VGroup()
        for start, end, color, side in jumps:
            angle = side * m.PI / 2 if side < 0 else m.PI / 3
            arc = m.ArcBetweenPoints(line.n2p(start), line.n2p(end), angle=angle, color=color, stroke_width=4)
            arcs.add(arc)
            self.play(m.Create(arc), m.MoveAlongPath(frog, arc), run_time=1.4)
            self.wait(0.3)

        result = tex("4", "=", "2", r"\cdot 12", "-", "1", r"\cdot 20", size=48).move_to(m.UP * 1.9)
        result[0].set_color(AMBER)
        result[2:4].set_color(BLUE)
        result[5:7].set_color(RED)
        self.play(m.Write(result))
        self.wait(1.5)

        question = words("¿Se puede caer en 1, 2 o 3?", size=34).to_edge(m.UP, buff=0.6)
        self.play(m.FadeOut(arcs), m.FadeOut(result), m.Transform(title, question))
        self.wait(1)

        reach = m.VGroup(*[m.Dot(line.n2p(k), radius=0.09, color=GREEN) for k in range(0, 29, 4)])
        self.play(m.LaggedStart(*[m.GrowFromCenter(d) for d in reach], lag_ratio=0.15), m.FadeOut(frog))
        self.play(labels.animate.set_color(GREEN))
        answer = words("No: solo se cae en múltiplos de 4", size=34).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, answer))
        self.wait(1.5)

        gcd = tex(r"4 = \operatorname{mcd}(12, 20)", size=44, color=AMBER).move_to(m.UP * 1.9)
        self.play(m.Write(gcd))
        self.wait(1.5)

        rule = tex(r"\operatorname{mcd}(a, b) = a x + b y", size=54).move_to(m.UP * 1.9)
        note = words("el paso más corto que se logra combinando $a$ y $b$ es su mcd", size=30, color=MUTED).next_to(line, m.DOWN, buff=1.1)
        self.play(m.TransformMatchingTex(gcd, rule))
        self.play(m.FadeIn(note))
        self.wait(3)
