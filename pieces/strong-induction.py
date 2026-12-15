import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, AMBER, GREEN

NODES = {
    "60": (0, 1.9),
    "6": (-2.2, 0.5),
    "10": (2.2, 0.5),
    "2a": (-3.3, -0.9),
    "3": (-1.1, -0.9),
    "2b": (1.1, -0.9),
    "5": (3.3, -0.9),
}
EDGES = [("60", "6"), ("60", "10"), ("6", "2a"), ("6", "3"), ("10", "2b"), ("10", "5")]
PRIMES = ["2a", "3", "2b", "5"]


class Room(Piece):
    def construct(self):
        title = words("Todo entero mayor que 1 es producto de primos", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        self.play(m.FadeIn(title))
        labels = {key: tex(key.rstrip("ab"), size=48).move_to([x, y, 0]) for key, (x, y) in NODES.items()}
        self.play(m.Write(labels["60"]))
        self.wait(0.6)
        for parent in ["60", "6", "10"]:
            children = [child for p, child in EDGES if p == parent]
            lines = [m.Line(labels[parent].get_bottom(), labels[child].get_top(), buff=0.15, color=DIM) for child in children]
            self.play(*[m.Create(line) for line in lines], *[m.FadeIn(labels[child], shift=m.DOWN * 0.2) for child in children])
            self.wait(0.6)
        rings = m.VGroup(*[m.Circle(radius=0.42, color=AMBER).move_to(labels[key]) for key in PRIMES])
        self.play(*[labels[key].animate.set_color(AMBER) for key in PRIMES], m.Create(rings))
        result = tex(r"60 = 2^2 \cdot 3 \cdot 5", size=46, color=AMBER).move_to(m.DOWN * 2.1)
        self.play(m.Write(result))
        self.wait(1.2)

        boxes = m.VGroup(*[m.SurroundingRectangle(labels[key], color=TEAL, buff=0.15) for key in ["6", "10"]])
        note = words("para 60 se usan los casos 6 y 10, no el 59", size=32, color=TEAL).to_edge(m.DOWN, buff=0.5)
        self.play(m.Create(boxes), m.FadeIn(note))
        self.wait(2)

        end = tex(r"P(1), \dots, P(k) \;\Longrightarrow\; P(k+1)", size=44, color=TEAL).to_edge(m.UP, buff=0.55)
        self.play(m.Transform(title, end))
        self.wait(3)
