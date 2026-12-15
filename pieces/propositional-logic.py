import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, AMBER, RED

ROWS = [("V", "V"), ("V", "F"), ("F", "V"), ("F", "F")]
COLUMNS = [-4.6, -2.8, 0.4, 3.8]
TOP = 1.7
STEP = 0.85


def implies(p, q):
    return "F" if p == "V" and q == "F" else "V"


def either(p, q):
    return "V" if p == "F" or q == "V" else "F"


def cell(value, x, y):
    return tex(value, size=40, color=RED if value == "F" else INK).move_to([x, y, 0])


class Room(Piece):
    def construct(self):
        title = words("¿Dicen lo mismo estas dos fórmulas?", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        heads = m.VGroup(
            tex("p", size=40).move_to([COLUMNS[0], TOP, 0]),
            tex("q", size=40).move_to([COLUMNS[1], TOP, 0]),
            tex(r"p \to q", size=40, color=BLUE).move_to([COLUMNS[2], TOP, 0]),
            tex(r"\neg p \lor q", size=40, color=TEAL).move_to([COLUMNS[3], TOP, 0]),
        )
        rule = m.Line([-5.4, TOP - 0.45, 0], [5.0, TOP - 0.45, 0], color=DIM)
        self.play(m.FadeIn(title))
        self.play(m.Write(heads), m.Create(rule))
        self.wait(0.5)

        ys = [TOP - STEP * (i + 1) for i in range(len(ROWS))]
        for (p, q), y in zip(ROWS, ys):
            self.play(m.FadeIn(cell(p, COLUMNS[0], y)), m.FadeIn(cell(q, COLUMNS[1], y)), run_time=0.5)
        self.wait(0.8)

        left = m.VGroup(*[cell(implies(p, q), COLUMNS[2], y) for (p, q), y in zip(ROWS, ys)])
        for item in left:
            self.play(m.Write(item), run_time=0.6)
        self.wait(0.8)

        right = m.VGroup(*[cell(either(p, q), COLUMNS[3], y) for (p, q), y in zip(ROWS, ys)])
        for item in right:
            self.play(m.Write(item), run_time=0.6)
        self.wait(0.8)

        bands = m.VGroup(*[
            m.Rectangle(width=5.2, height=0.7, stroke_width=0, fill_color=AMBER, fill_opacity=0.18)
            .move_to([(COLUMNS[2] + COLUMNS[3]) / 2, y, 0])
            .set_z_index(-1)
            for y in ys
        ])
        for band in bands:
            self.play(m.FadeIn(band), run_time=0.45)
        answer = words("Coinciden en los cuatro casos", size=34).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, answer))
        self.wait(1)

        rule_text = tex(r"p \to q", r"\;\equiv\;", r"\neg p \lor q", size=54).move_to(m.DOWN * 2.9)
        rule_text[0].set_color(BLUE)
        rule_text[2].set_color(TEAL)
        self.play(m.Write(rule_text))
        self.wait(3)
