import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, AMBER, RED, GREEN

SLOTS = 7
STEP = 0.95
CONFIGS = [(2, 1, 2), (0, 3, 2), (5, 0, 0), (1, 1, 3)]


def x_of(i):
    return -2.85 + i * STEP


def layout(counts):
    a, b, c = counts
    return [a, a + 1 + b]


class Room(Piece):
    def construct(self):
        title = words("5 frutas de 3 tipos, se pueden repetir", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        self.play(m.FadeIn(title))
        names = m.VGroup(
            words("manzanas", size=36, color=RED),
            words("peras", size=36, color=GREEN),
            words("mangos", size=36, color=AMBER),
        ).arrange(m.RIGHT, buff=1.2).move_to(m.UP * 1.9)
        self.play(m.FadeIn(names))

        bars_at = layout(CONFIGS[0])
        stars = m.VGroup()
        bars = m.VGroup()
        for i in range(SLOTS):
            if i in bars_at:
                bars.add(m.Line([x_of(i), -0.1, 0], [x_of(i), 1.0, 0], color=INK, stroke_width=6))
            else:
                stars.add(m.Star(n=5, outer_radius=0.28, color=BLUE, fill_opacity=0.9).move_to([x_of(i), 0.45, 0]))
        counts = tex(r"(2,\ 1,\ 2)", size=44, color=MUTED).move_to(m.DOWN * 0.9)
        self.play(m.LaggedStart(*[m.FadeIn(s) for s in stars], lag_ratio=0.1), m.Create(bars))
        self.play(m.Write(counts))
        self.wait(1.2)

        for config in CONFIGS[1:]:
            where = layout(config)
            free = [i for i in range(SLOTS) if i not in where]
            moves = [bar.animate.move_to([x_of(i), 0.45, 0]) for bar, i in zip(bars, where)]
            moves += [star.animate.move_to([x_of(i), 0.45, 0]) for star, i in zip(stars, free)]
            new_counts = tex(rf"({config[0]},\ {config[1]},\ {config[2]})", size=44, color=MUTED).move_to(m.DOWN * 0.9)
            self.play(*moves, m.Transform(counts, new_counts), run_time=1.1)
            self.wait(1)

        rule = words("7 posiciones: se escoge dónde van las 2 barras", size=34, color=TEAL).move_to(m.DOWN * 2.0)
        self.play(m.FadeIn(rule))
        total = tex(r"\binom{5 + 3 - 1}{2} = \binom{7}{2} = 21", size=48, color=AMBER).to_edge(m.DOWN, buff=0.4)
        self.play(m.Write(total))
        self.wait(3)
