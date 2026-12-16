import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, INK

TOP, DROP = 1.85, 0.95


def calls(n):
    a, b = 1, 1
    for _ in range(n - 1):
        a, b = b, 1 + a + b
    return b


class Room(Piece):
    def construct(self):
        title = words("Una función que se llama a sí misma", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        law = tex(r"f(n) = n \cdot f(n-1)", size=46, color=BLUE).move_to([3.8, 2.0, 0])
        base = tex(r"f(0) = 1", size=46, color=GREEN).move_to([3.8, 1.35, 0])
        self.play(m.FadeIn(title), m.FadeIn(law), m.FadeIn(base))
        self.wait(0.4)

        def frame(n, text, color):
            x, y = -5.0 + 0.38 * (4 - n), TOP - DROP * (4 - n)
            return m.VGroup(m.Rectangle(width=3.3, height=0.68, color=color, fill_color=color, fill_opacity=0.2, stroke_width=3), tex(text, size=36)).move_to([x, y, 0])

        waits = m.VGroup(words("cada llamada queda esperando", size=28).move_to([3.8, 0.55, 0]), words("la respuesta de la siguiente", size=28).move_to([3.8, 0.1, 0]))
        frames, arrows = {}, {}
        for n in range(4, -1, -1):
            frames[n] = frame(n, rf"f({n}) = {n} \cdot f({n - 1})" if n else "f(0) = 1", BLUE if n else GREEN)
            moves = [m.FadeIn(frames[n], shift=[0, -0.2, 0])]
            if n < 4:
                x, y, _ = frames[n].get_center()
                arrows[n] = m.Arrow([x + 1.1, y + DROP - 0.34, 0], [x + 1.1, y + 0.34, 0], buff=0.02, color=MUTED, stroke_width=4, tip_length=0.14, max_tip_length_to_length_ratio=0.6)
                moves.append(m.FadeIn(arrows[n]))
            if n == 2:
                moves.append(m.FadeIn(waits))
            self.play(*moves, run_time=0.6)
            self.wait(0.2)
        stop = words("el caso base no llama a nadie", size=28, color=GREEN).move_to([3.8, -0.65, 0])
        self.play(m.FadeIn(stop), run_time=0.5)
        self.wait(0.6)
        value = 1
        for n in range(1, 5):
            past, value = value, value * n
            x, y, _ = frames[n].get_center()
            carry = tex(str(past), size=40, color=AMBER).move_to([x + 2.1, y - DROP, 0])
            self.play(m.FadeIn(carry), run_time=0.2)
            fresh = frame(n, rf"f({n}) = {n} \cdot {past} = {value}", AMBER)
            self.play(carry.animate.move_to([x + 2.1, y, 0]), run_time=0.4)
            self.play(m.FadeOut(carry), m.FadeOut(frames[n]), m.FadeIn(fresh), run_time=0.4)
            frames[n] = fresh
        assert value == math.factorial(4)
        self.wait(0.5)
        assert calls(30) == 2692537
        warn = m.VGroup(
            words("si cada una llama a dos, como Fibonacci:", size=28, color=MUTED).move_to([3.8, -1.45, 0]),
            tex(r"F(n) = F(n-1) + F(n-2)", size=40).move_to([3.8, -1.98, 0]),
            words("$F(30)$ hace 2 692 537 llamadas", size=28, color=ORANGE).move_to([3.8, -2.55, 0]),
        )
        for part in warn:
            self.play(m.FadeIn(part), run_time=0.5)
            self.wait(0.3)
        self.wait(1.2)
        end = words("Baja hasta lo que ya se sabe y sube con la respuesta", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
