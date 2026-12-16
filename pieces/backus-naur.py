import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK


def sketch(spots, links):
    nodes = {name: (tex(text, size=44, color=AMBER) if kind else words(text, size=28, color=INK)).move_to([x, y, 0]) for name, (text, kind, x, y) in spots.items()}
    lines = []
    for a, b in links:
        p, q = spots[a][2:], spots[b][2:]
        reach = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
        ux, uy = (q[0] - p[0]) / reach, (q[1] - p[1]) / reach
        gap = 0.26 / max(abs(uy), 0.35)
        lines.append(m.Line([p[0] + gap * ux, p[1] + gap * uy, 0], [q[0] - gap * ux, q[1] - gap * uy, 0], color=MUTED, stroke_width=3))
    return m.VGroup(*lines, *nodes.values())


def rule(name, body, y, color=INK, size=30):
    left = tex(rf"\langle \text{{{name}}} \rangle", size=size, color=color)
    sign = tex("::=", size=size, color=MUTED)
    right = tex(body, size=size, color=color)
    left.move_to([0.9 + left.width / 2, y, 0])
    sign.move_to([2.6, y, 0])
    right.move_to([2.95 + right.width / 2, y, 0])
    return m.VGroup(left, sign, right)


class Room(Piece):
    def construct(self):
        title = words("Cómo se define un número entero", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        target = tex("-307", size=54, color=AMBER).move_to([-3.5, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(target))
        names = r"\langle \text{%s} \rangle"
        number, digit = names % "número", names % "dígito"
        head = words("BNF", size=32, color=BLUE).move_to([3.8, 2.15, 0])
        lines = m.VGroup(rule("entero", number + r" \mid -" + number, 1.6), rule("número", digit + r" \mid " + digit + number, 1.05), rule("dígito", r"0 \mid 1 \mid \cdots \mid 9", 0.5))
        self.play(m.FadeIn(head), m.LaggedStart(*[m.FadeIn(line) for line in lines], lag_ratio=0.4), run_time=1.6)
        deep = sketch({"e": ("entero", False, -4.6, 1.3), "m": ("-", True, -5.6, 0.4), "n": ("número", False, -3.9, 0.4), "d": ("dígito", False, -4.9, -0.5), "o": ("número", False, -2.9, -0.5), "x": ("3", True, -4.9, -1.4),
                       "f": ("dígito", False, -3.8, -1.4), "p": ("número", False, -1.8, -1.4), "y": ("0", True, -3.8, -2.3), "g": ("dígito", False, -1.8, -2.3), "z": ("7", True, -1.8, -3.15)},
                      [("e", "m"), ("e", "n"), ("n", "d"), ("n", "o"), ("d", "x"), ("o", "f"), ("o", "p"), ("f", "y"), ("p", "g"), ("g", "z")])
        self.play(m.LaggedStart(*[m.FadeIn(part) for part in deep], lag_ratio=0.1), run_time=2.6)
        turn = words("para repetir, la regla se llama a sí misma", size=28, color=BLUE).move_to([3.8, -0.15, 0])
        self.play(m.FadeIn(turn))
        self.wait(1.3)
        more = words("BNF extendida", size=32, color=GREEN).move_to([3.8, -0.95, 0])
        short = rule("entero", "[\\,-\\,]\\ " + digit + r"\ \{\, " + digit + r" \,\}", -1.5, GREEN)
        self.play(m.FadeIn(more), m.FadeIn(short))
        marks = m.VGroup(tex(r"[\ \ ]", size=38, color=GREEN).move_to([2.2, -2.2, 0]), words("puede estar o no", size=28, color=MUTED).move_to([4.6, -2.2, 0]), tex(r"\{\ \ \}", size=38, color=GREEN).move_to([2.2, -2.75, 0]), words("cero o más veces", size=28, color=MUTED).move_to([4.6, -2.75, 0]))
        self.play(m.FadeIn(marks))
        self.wait(0.8)
        flat = sketch({"e": ("entero", False, -3.5, 1.1), "m": ("-", True, -5.6, -0.2), "d": ("dígito", False, -4.3, -0.2), "f": ("dígito", False, -2.8, -0.2), "g": ("dígito", False, -1.3, -0.2), "x": ("3", True, -4.3, -1.4), "y": ("0", True, -2.8, -1.4), "z": ("7", True, -1.3, -1.4)},
                      [("e", "m"), ("e", "d"), ("e", "f"), ("e", "g"), ("d", "x"), ("f", "y"), ("g", "z")])
        self.play(m.FadeOut(deep), run_time=0.5)
        self.play(m.LaggedStart(*[m.FadeIn(part) for part in flat], lag_ratio=0.08), run_time=1.6)
        same = words("los mismos números, con menos reglas", size=28, color=GREEN).move_to([-3.5, -2.3, 0])
        self.play(m.FadeIn(same))
        self.wait(1.2)
        end = words("La notación extendida es más corta, no más poderosa", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
