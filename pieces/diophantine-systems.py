import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, AMBER, GREEN


def matrix(rows, color=INK):
    return m.IntegerMatrix(rows, h_buff=1.1, v_buff=0.8).set_color(color).scale(0.95)


class Room(Piece):
    def construct(self):
        title = words("Operaciones de columna con enteros, sin dividir", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        self.play(m.FadeIn(title))
        states = [
            ([[4, 6], [2, 5]], None),
            ([[4, 2], [2, 3]], r"C_2 \to C_2 - C_1"),
            ([[0, 2], [-4, 3]], r"C_1 \to C_1 - 2C_2"),
            ([[2, 0], [3, -4]], r"C_1 \leftrightarrow C_2"),
            ([[2, 0], [3, 4]], r"C_2 \to -C_2"),
        ]
        current = matrix(states[0][0]).move_to([-2.6, 0.2, 0])
        self.play(m.FadeIn(current))
        label = None
        for rows, move in states[1:]:
            new = matrix(rows).move_to([-2.6, 0.2, 0])
            note = tex(move, size=40, color=TEAL).move_to([2.8, 0.2, 0])
            if label is None:
                self.play(m.Write(note))
                label = note
            else:
                self.play(m.Transform(label, note))
            self.play(m.Transform(current, new), run_time=1.1)
            self.wait(0.8)
        self.play(m.FadeOut(label))
        corner = m.SurroundingRectangle(current, color=AMBER, buff=0.15)
        shape = words("triangular, con diagonal positiva", size=32, color=AMBER).move_to([2.8, 0.6, 0])
        name = words("forma normal de Hermite", size=36, color=AMBER).move_to([2.8, -0.2, 0])
        self.play(m.Create(corner), m.FadeIn(shape), m.FadeIn(name))
        self.wait(1.5)
        use = words("El sistema $A\\mathbf{x} = \\mathbf{b}$ se resuelve de arriba hacia abajo", size=32, color=GREEN).to_edge(m.DOWN, buff=0.7)
        self.play(m.FadeIn(use))
        self.wait(3)
