import manimgx as m
from style import Piece, Plane, tex, words, MUTED, DIM, BLUE, TEAL, AMBER, GREEN

STEPS = [
    ([[1, 1, 4], [1, -1, 2]], None, ((-0.8, 4.8), (4.8, -0.8)), ((1.2, -0.8), (5.4, 3.4))),
    ([[1, 1, 4], [0, -2, -2]], "F_2 - F_1", ((-0.8, 4.8), (4.8, -0.8)), ((-0.8, 1), (5.4, 1))),
    ([[1, 1, 4], [0, 1, 1]], r"-\tfrac{1}{2} F_2", ((-0.8, 4.8), (4.8, -0.8)), ((-0.8, 1), (5.4, 1))),
    ([[1, 0, 3], [0, 1, 1]], "F_1 - F_2", ((3, -0.8), (3, 4.8)), ((-0.8, 1), (5.4, 1))),
]


def augmented(rows):
    table = m.VGroup()
    for y, row in zip((0.36, -0.36), rows):
        for right, n in zip((-0.8, 0.2, 1.35), row):
            entry = tex(str(n), size=52)
            table.add(entry.move_to([right - entry.width / 2, y, 0]))
    table.add(m.Line([0.5, 0.65, 0], [0.5, -0.65, 0], color=MUTED, stroke_width=3))
    table.add(tex(r"\Bigg(", size=52).move_to([-1.4, 0, 0]), tex(r"\Bigg)", size=52).move_to([1.7, 0, 0]))
    return table.shift([3.45, 0.9, 0])


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-5.5, -2.4), unit=0.95)
        title = words("Cambiar las filas sin perder la solución", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(
            m.Line(plane.at(-0.8, 0), plane.at(5.4, 0), color=DIM, stroke_width=2),
            m.Line(plane.at(0, -0.8), plane.at(0, 4.8), color=DIM, stroke_width=2),
        )
        rows, _, a, b = STEPS[0]
        first = m.Line(plane.at(*a[0]), plane.at(*a[1]), color=BLUE, stroke_width=5)
        second = m.Line(plane.at(*b[0]), plane.at(*b[1]), color=TEAL, stroke_width=5)
        table = augmented(rows)
        dot = m.Dot(plane.at(3, 1), radius=0.12, color=AMBER).set_z_index(3)
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(table))
        self.play(m.Create(first), m.Create(second), run_time=1.4)
        self.play(m.GrowFromCenter(dot))
        self.wait(1.4)
        note = None
        for rows, label, a, b in STEPS[1:]:
            step = tex(label, size=42, color=AMBER).move_to([3.6, 2.3, 0])
            changes = [m.FadeIn(step)] + ([m.FadeOut(note)] if note else [])
            self.play(*changes, run_time=0.6)
            following = augmented(rows)
            self.play(
                m.FadeOut(table), m.FadeIn(following),
                first.animate.put_start_and_end_on(plane.at(*a[0]), plane.at(*a[1])),
                second.animate.put_start_and_end_on(plane.at(*b[0]), plane.at(*b[1])),
                run_time=1.6,
            )
            table, note = following, step
            self.wait(1.3)
        answer = tex(r"x = 3 \qquad y = 1", size=52, color=GREEN).move_to([3.6, -1.1, 0])
        end = words("Las rectas se mueven, el cruce no", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(note), m.FadeIn(answer))
        self.play(m.FadeOut(title), m.FadeIn(end), m.Indicate(dot, color=AMBER, scale_factor=1.6))
        self.wait(3)
