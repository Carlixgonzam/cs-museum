import manimgx as m
from style import Piece, tex, words, blend, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

ARRIVALS = [4, 2, 5, 1, 3]
SIDE, LEFT, TOP, LOW = 0.95, -5.4, 0.95, -1.55


class Room(Piece):
    def construct(self):
        title = words("En urgencias no se atiende por orden de llegada", size=36, color=MUTED).to_edge(m.UP, buff=0.5)

        def place(k, y):
            return [LEFT + SIDE * k, y, 0]

        def patient(value, k, y):
            color = blend((RED, AMBER, GREEN), (value - 1) / 4)
            return m.VGroup(m.Circle(radius=0.36, color=color, fill_color=color, fill_opacity=0.35, stroke_width=4), tex(str(value), size=38)).move_to(place(k, y)).set_z_index(3)

        rule = words("1 es lo más urgente, 5 lo menos", size=28).move_to([3.8, 2.1, 0])
        names = [words("como van llegando", size=26, color=BLUE).move_to([-3.5, TOP + 0.85, 0]), words("siempre en orden", size=26, color=ORANGE).move_to([-3.5, LOW + 0.85, 0])]
        floors = [m.Line([LEFT - 0.5, y - 0.5, 0], [LEFT + 4 * SIDE + 0.5, y - 0.5, 0], color=MUTED, stroke_width=3) for y in (TOP, LOW)]
        self.play(m.FadeIn(title), m.FadeIn(rule), *[m.FadeIn(part) for part in (*names, *floors)])
        loose, kept = [], []
        for value in ARRIVALS:
            one = patient(value, len(loose), TOP)
            spot = sum(old < value for old, _ in kept)
            later = kept[spot:]
            other = patient(value, spot, LOW)
            moves = [m.FadeIn(one, shift=[-0.3, 0, 0])]
            if later:
                self.play(*[ball.animate.shift([SIDE, 0, 0]) for _, ball in later], run_time=0.4)
            moves.append(m.FadeIn(other, shift=[0, -0.3, 0]))
            self.play(*moves, run_time=0.45)
            loose.append((value, one))
            kept.insert(spot, (value, other))
            self.wait(0.15)
        head = [words("llegar", size=26, color=MUTED).move_to([4.35, 1.35, 0]), words("atender", size=26, color=MUTED).move_to([6.0, 1.35, 0])]
        table = [("sin orden", "O(1)", "O(n)", BLUE, 0.8), ("en orden", "O(n)", "O(1)", ORANGE, 0.2), ("montículo", r"O(\log n)", r"O(\log n)", GREEN, -0.4)]

        def cells(k):
            name, put, take, color, y = table[k]
            return words(name, size=28, color=color).move_to([2.4, y, 0]), tex(put, size=32, color=color).move_to([4.35, y, 0]), tex(take, size=32, color=color).move_to([6.0, y, 0])

        rows = [cells(k) for k in range(3)]
        self.play(*[m.FadeIn(one) for one in head], *[m.FadeIn(part) for row in rows[:2] for part in row[:2]])
        self.wait(0.6)
        for turn in range(2):
            eye = m.Circle(radius=0.44, color=INK, stroke_width=5).move_to(place(0, TOP)).set_z_index(5)
            self.play(m.FadeIn(eye), run_time=0.2)
            for k in range(1, len(loose)):
                self.play(eye.animate.move_to(place(k, TOP)), run_time=0.25)
            best = min(range(len(loose)), key=lambda k: loose[k][0])
            self.play(eye.animate.move_to(place(best, TOP)), run_time=0.3)
            value, ball = loose.pop(best)
            first, other = kept.pop(0)
            assert value == first
            moves = [m.FadeOut(ball, shift=[0, 0.5, 0]), m.FadeOut(other, shift=[0, 0.5, 0]), m.FadeOut(eye)]
            if turn == 0:
                moves += [m.FadeIn(rows[0][2]), m.FadeIn(rows[1][2])]
            self.play(*moves, run_time=0.6)
            moves = [rest.animate.shift([-SIDE, 0, 0]) for _, rest in kept]
            moves += [ball.animate.move_to(place(k, TOP)) for k, (_, ball) in enumerate(loose) if k >= best]
            self.play(*moves, run_time=0.4)
        notes = m.VGroup(
            words("arriba hay que mirarlos a todos;", size=28, color=BLUE).move_to([3.8, -1.2, 0]),
            words("abajo, correr a los que siguen", size=28, color=ORANGE).move_to([3.8, -1.65, 0]),
        )
        self.play(m.FadeIn(notes))
        self.wait(0.9)
        best = words("el montículo reparte el trabajo en los dos", size=28, color=GREEN).move_to([3.8, -2.4, 0])
        self.play(*[m.FadeIn(part) for part in rows[2]], m.FadeIn(best))
        self.wait(1.5)
        end = words("Sale el más urgente, no el que llegó primero", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
