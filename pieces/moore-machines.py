import manimgx as m
from style import Piece, Machine, tape, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

WORD = "1101"
LEFT, SIDE = -4.9, 0.62


class Room(Piece):
    def construct(self):
        title = words("El residuo al dividir por 3, leyendo en binario", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        machine = Machine({"0": (-5.6, 1.0), "1": (-3.5, 1.0), "2": (-1.4, 1.0)}, radius=0.5)
        states = m.VGroup(*[machine.state(name, f"q_{name} / {name}", size=30) for name in "012"])
        arrows = m.VGroup(machine.entry("0"), machine.loop("0", "0"), machine.edge("0", "1", "1", 0.16), machine.edge("1", "0", "1", 0.16), machine.edge("1", "2", "0", 0.16), machine.edge("2", "1", "0", 0.16), machine.loop("2", "1"))
        self.play(m.FadeIn(title), m.FadeIn(states), m.FadeIn(arrows))
        idea = words("cada estado lleva su respuesta escrita", size=28, color=GREEN).move_to([3.8, 2.1, 0])
        step = words("leer un bit duplica el número y suma el bit", size=28, color=MUTED).move_to([3.8, 1.55, 0])
        self.play(m.FadeIn(idea))
        self.play(m.FadeIn(step))
        self.wait(0.8)
        names = m.VGroup(words("entrada", size=28, color=MUTED).move_to([-5.9, -1.3, 0]), words("salida", size=28, color=MUTED).move_to([-5.9, -2.3, 0]))
        entry = tape(WORD, LEFT + SIDE, -1.3, SIDE)
        boxes = tape(" " * 5, LEFT, -2.3, SIDE)
        self.play(m.FadeIn(names), m.FadeIn(entry), m.FadeIn(boxes))
        columns = (2.0, 3.9, 5.7)
        head = m.VGroup(*[words(text, size=28, color=MUTED).move_to([x, 0.75, 0]) for x, text in zip(columns, ("leído", "número", "residuo"))])
        glow = machine.glow("0")
        value = 0
        self.play(m.FadeIn(head), m.FadeIn(glow))
        for k in range(5):
            moves = []
            if k:
                value = 2 * value + int(WORD[k - 1])
                moves += [glow.animate.move_to(machine.at(str(value % 3))), entry[k - 1][1].animate.set_color(AMBER)]
            y = 0.2 - 0.52 * k
            row = m.VGroup(tex(WORD[:k] or r"\lambda", size=36).move_to([columns[0], y, 0]), tex(str(value), size=36).move_to([columns[1], y, 0]), tex(str(value % 3), size=36, color=GREEN).move_to([columns[2], y, 0]))
            answer = tex(str(value % 3), size=38, color=GREEN).move_to([LEFT + SIDE * (k + 0.5), -2.3, 0])
            self.play(*moves, m.FadeIn(row), m.FadeIn(answer), run_time=0.9)
            self.wait(0.5)
            if k == 0:
                early = words("responde antes de leer", size=28, color=AMBER).move_to([-3.5, -3.0, 0])
                self.play(m.FadeIn(early))
                self.wait(0.8)
                self.play(m.FadeOut(early), run_time=0.3)
        count = words("4 símbolos de entrada, 5 de salida", size=28, color=AMBER).move_to([-3.5, -3.0, 0])
        check = tex(r"13 = 3 \cdot 4 + 1", size=42).move_to([3.8, -2.75, 0])
        self.play(m.FadeIn(count), m.FadeIn(check))
        self.wait(1.2)
        end = words("En una máquina de Moore, la respuesta es del estado", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
