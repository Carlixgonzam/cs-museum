import manimgx as m
from style import Piece, tex, words, blend, MUTED, DIM, BLUE, TEAL, GREEN, AMBER, ORANGE, RED, INK

LEFT, LOW, SIDE = -5.9, -2.9, 0.76


def cell(i, j, color, side=SIDE):
    return m.Square(side_length=side * 0.92, color=color, fill_color=color, fill_opacity=0.75, stroke_width=0).move_to([LEFT + side * (i + 0.5), LOW + side * (j + 0.5), 0])


class Room(Piece):
    def construct(self):
        title = words("Una letra para escribir sumas largas", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        symbol = tex(r"\sum_{k=1}^{6}", "(2k - 1)", size=64).move_to([3.4, 1.35, 0])
        symbol[1].set_color(AMBER)
        self.play(m.FadeIn(title), m.FadeIn(symbol))
        x = symbol[0].get_center()[0]
        notes = m.VGroup(words("hasta 6", size=28, color=MUTED).move_to([x - 1.35, 2.1, 0]), words("desde 1", size=28, color=MUTED).move_to([x - 1.35, 0.6, 0]), words("lo que se suma", size=28, color=AMBER).move_to([symbol[1].get_center()[0] + 0.1, 0.6, 0]))
        self.play(m.LaggedStart(*[m.FadeIn(note) for note in notes], lag_ratio=0.5), run_time=1.5)
        self.wait(0.6)
        shown = None
        corners = []
        for k in range(1, 7):
            color = blend([BLUE, TEAL, GREEN, AMBER, ORANGE], (k - 1) / 5)
            spots = [(k - 1, j) for j in range(k)] + [(i, k - 1) for i in range(k - 2, -1, -1)]
            corner = m.VGroup(*[cell(i, j, color) for i, j in spots])
            corners.append(corner)
            row = m.VGroup(tex(f"k = {k}:", size=40, color=MUTED).move_to([2.0, -0.4, 0]), tex(f"2 \\cdot {k} - 1 = {2 * k - 1}", size=40, color=color).move_to([4.4, -0.4, 0]),
                           tex(" + ".join(str(2 * n - 1) for n in range(1, k + 1)) + f" = {k * k}", size=40).move_to([3.5, -1.2, 0]))
            changes = [m.LaggedStart(*[m.FadeIn(part) for part in corner], lag_ratio=0.12)]
            if shown:
                self.remove(shown)
            self.add(row)
            self.play(*changes, run_time=0.8)
            self.wait(0.35)
            shown = row
        whole = tex(r"\sum_{k=1}^{n} (2k - 1) = n^2", size=48, color=GREEN).move_to([3.5, -2.5, 0])
        self.play(m.FadeIn(whole))
        self.wait(1.2)
        self.play(*[m.FadeOut(part) for part in (*corners, shown, symbol, notes)], whole.animate.move_to([3.6, 1.9, 0]), run_time=0.7)
        steps = m.VGroup(*[m.VGroup(*[cell(i, 5 - k, BLUE) for i in range(k)]) for k in range(1, 6)])
        fill = m.VGroup(*[m.VGroup(*[cell(i, 5 - k, ORANGE) for i in range(k, 6)]) for k in range(1, 6)])
        ask = tex("1 + 2 + 3 + 4 + 5 =", r"\sum_{k=1}^{5} k", size=42, color=BLUE).move_to([3.6, 0.5, 0])
        self.play(m.LaggedStart(*[m.FadeIn(step) for step in steps], lag_ratio=0.3), m.FadeIn(ask), run_time=1.4)
        twin = words("dos escaleras iguales llenan 5 por 6", size=30, color=ORANGE).move_to([3.6, -0.6, 0])
        fill.shift([0.0, 3.2, 0])
        self.play(m.FadeIn(fill), m.FadeIn(twin))
        self.play(fill.animate.shift([0, -3.2, 0]), run_time=1.2)
        half = tex(r"\sum_{k=1}^{n} k = \frac{n(n + 1)}{2}", size=48, color=GREEN).move_to([3.6, -1.9, 0])
        self.play(m.FadeIn(half))
        self.wait(1)
        end = words("Muchas sumas largas tienen una fórmula corta", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
