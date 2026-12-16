import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

LEFT, FLOOR, WIDE, TALL = -6.5, -2.6, 5.3, 4.6
RIGHT_N, TOP_N = 16, 100
LIMIT = 10 ** 9


def reach(steps):
    low, high = 1, LIMIT + 1
    while high - low > 1:
        middle = (low + high) // 2
        if steps(middle) <= LIMIT:
            low = middle
        else:
            high = middle
    return low


class Room(Piece):
    def construct(self):
        title = words("¿Qué parte de la cuenta importa?", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        count = tex("3n^2", "+", "10n", size=56).move_to([3.8, 2.35, 0])
        count[0].set_color(BLUE)
        count[2].set_color(AMBER)
        self.play(m.FadeIn(title), m.FadeIn(count))
        self.wait(0.3)
        rows = m.VGroup()
        for k, n in enumerate((10, 100, 1000)):
            big, small = 3 * n * n, 10 * n
            share = small / (big + small)
            y = 1.4 - 1.35 * k
            label = tex(f"n = {n}", size=34).move_to([0, y + 0.5, 0]).align_to([-6.4, 0, 0], m.LEFT)
            first = m.Rectangle(width=5.6 * (1 - share), height=0.5, color=BLUE, fill_color=BLUE, fill_opacity=0.8, stroke_width=0).move_to([-6.4 + 2.8 * (1 - share), y, 0])
            second = m.Rectangle(width=5.6 * share, height=0.5, color=AMBER, fill_color=AMBER, fill_opacity=0.9, stroke_width=0).move_to([-0.8 - 2.8 * share, y, 0])
            part = {10: "25", 100: "3.2", 1000: "0.33"}[n]
            assert abs(float(part) - 100 * share) < 0.05
            note = words(f"el $10n$ pesa {part}\\%", size=28, color=AMBER).move_to([3.8, y, 0])
            rows.add(m.VGroup(label, first, second, note))
            self.play(m.FadeIn(rows[-1]), run_time=0.7)
            self.wait(0.5)
        law = tex(r"3n^2 + 10n \ \text{ es } \ O(n^2)", size=46, color=GREEN).move_to([3.8, -2.4, 0])
        self.play(m.FadeIn(law))
        self.wait(1)
        self.play(m.FadeOut(rows), m.FadeOut(law), m.FadeOut(count), run_time=0.6)

        def at(n, steps):
            return [LEFT + WIDE * n / RIGHT_N, FLOOR + TALL * steps / TOP_N, 0]

        axes = m.VGroup(m.Arrow(at(0, 0), at(17.4, 0), buff=0, color=MUTED, stroke_width=3, tip_length=0.16), m.Arrow(at(0, 0), at(0, 104), buff=0, color=MUTED, stroke_width=3, tip_length=0.16))
        names = m.VGroup(tex("n", size=32, color=MUTED).move_to([at(17.4, 0)[0], FLOOR - 0.3, 0]), words("pasos", size=26, color=MUTED).move_to([LEFT + 0.55, FLOOR + TALL + 0.2, 0]))
        plans = [
            (r"\log_2 n", lambda n: math.log2(n), GREEN, (16, 4), (0.5, 0.22)),
            ("n", lambda n: n, BLUE, (16, 16), (0.3, 0.12)),
            (r"n\log_2 n", lambda n: n * math.log2(n), AMBER, (16, 64), (0.35, 0.28)),
            ("n^2", lambda n: n * n, ORANGE, (10, 100), (0.32, 0.12)),
            ("2^n", lambda n: 2 ** n, RED, (math.log2(100), 100), (-0.28, 0.2)),
        ]
        self.play(m.FadeIn(axes), m.FadeIn(names))
        curves, labels = [], []
        for text, steps, color, (end, high), (dx, dy) in plans:
            spots = [at(1 + (end - 1) * k / 60, steps(1 + (end - 1) * k / 60)) for k in range(61)]
            curves.append(m.VMobject(color=color, stroke_width=5).set_points_as_corners(spots))
            x, y, _ = at(end, high)
            labels.append(tex(text, size=34, color=color).move_to([x + dx, y + dy, 0]))
        self.play(*[m.Create(curve) for curve in curves], run_time=2)
        self.play(*[m.FadeIn(label) for label in labels], run_time=0.5)
        head = m.VGroup(
            words("con mil millones de pasos por segundo,", size=28, color=MUTED).move_to([3.8, 2.1, 0]),
            words("el $n$ que alcanza a terminar en uno:", size=28, color=MUTED).move_to([3.8, 1.65, 0]),
        )
        self.play(m.FadeIn(head))
        table = [("n", "mil millones", reach(lambda n: n), BLUE), (r"n\log_2 n", "39 millones", reach(lambda n: n * math.log2(n)), AMBER), ("n^2", "31 mil", reach(lambda n: n * n), ORANGE), ("2^n", "29", reach(lambda n: 2 ** min(n, 99)), RED)]
        assert [row[2] for row in table][0] == LIMIT and 39 * 10 ** 6 <= table[1][2] < 40 * 10 ** 6 and 31000 <= table[2][2] < 32000 and table[3][2] == 29
        for k, (text, size, _, color) in enumerate(table):
            y = 0.85 - 0.65 * k
            self.play(m.FadeIn(tex(text, size=42, color=color).move_to([2.2, y, 0])), m.FadeIn(words(size, size=32, color=color).move_to([4.9, y, 0])), run_time=0.45)
            self.wait(0.15)
        faster = m.VGroup(
            words("con un computador mil veces más rápido,", size=28).move_to([3.8, -2.0, 0]),
            words("$2^n$ solo pasa de 29 a 39", size=28, color=RED).move_to([3.8, -2.5, 0]),
        )
        assert 2 ** 39 <= 10 ** 12 < 2 ** 40
        self.play(m.FadeIn(faster))
        self.wait(1.5)
        end = words("Cuando $n$ crece, solo importa el término que más crece", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
