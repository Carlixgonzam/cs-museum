import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, AMBER, RED, GREEN

STEPS = [
    (r"\left(\frac{3}{101}\right)", INK, None),
    (r"= \left(\frac{101}{3}\right)", BLUE, "reciprocidad, porque $101 \\equiv 1 \\pmod 4$"),
    (r"= \left(\frac{2}{3}\right)", TEAL, "$101 \\equiv 2 \\pmod 3$"),
    (r"= -1", RED, "2 no es cuadrado módulo 3"),
]


class Room(Piece):
    def construct(self):
        title = words("¿Es 3 un cuadrado módulo 101?", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        self.play(m.FadeIn(title))
        for k, (formula, color, note) in enumerate(STEPS):
            y = 1.9 - 1.15 * k
            item = tex(formula, size=46, color=color).move_to([-4.8, y, 0], aligned_edge=m.LEFT)
            self.play(m.Write(item))
            if note:
                label = words(note, size=30, color=color).move_to([-1.6, y, 0], aligned_edge=m.LEFT)
                self.play(m.FadeIn(label))
            self.wait(1)
        verdict = words("No: $x^2 \\equiv 3 \\pmod{101}$ no tiene solución", size=34, color=AMBER).move_to(m.DOWN * 2.8)
        self.play(m.FadeIn(verdict))
        self.wait(1.5)
        end = words("Sin probar los 100 cuadrados, uno por uno", size=34).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, end))
        self.wait(3)
