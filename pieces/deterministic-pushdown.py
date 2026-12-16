import manimgx as m
from style import Piece, tape, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

STACK, BASE, SIDE = -3.5, -2.5, 0.62


def plate(k, letter):
    spot = [STACK, BASE + 0.29 + 0.54 * k, 0]
    return m.VGroup(m.Rectangle(width=1.0, height=0.48, color=BLUE, fill_color=BLUE, fill_opacity=0.6, stroke_width=2).move_to(spot), tex(letter, size=34).move_to(spot))


class Room(Piece):
    def construct(self):
        title = words("Cuándo dejar de apilar", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        law = words("determinista: nunca hay dos jugadas posibles", size=28).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(law))
        goal = m.VGroup(tex("w", "c", "w^R", size=48).move_to([3.8, 1.3, 0]), words("la $c$ avisa que llegó la mitad", size=28, color=GREEN).move_to([3.8, 0.7, 0]))
        goal[0][1].set_color(AMBER)
        word, left = "abcba", -3.5 - 2.5 * SIDE
        cells = tape(word, left, 1.9, SIDE)
        pointer = m.Triangle(color=AMBER, fill_color=AMBER, fill_opacity=1, stroke_width=0).scale(0.13).move_to([left + SIDE / 2, 1.42, 0])
        walls = m.VMobject(color=MUTED, stroke_width=4).set_points_as_corners([[STACK - 0.6, BASE + 2.0, 0], [STACK - 0.6, BASE, 0], [STACK + 0.6, BASE, 0], [STACK + 0.6, BASE + 2.0, 0]])
        self.play(m.FadeIn(goal), m.FadeIn(cells), m.FadeIn(pointer), m.FadeIn(walls))
        note, stack, middle = None, [], False
        for k, letter in enumerate(word):
            text, color = ("pone", BLUE) if not middle else ("quita", GREEN)
            if letter == "c":
                text, color, middle = "cambia: de aquí en adelante quita", AMBER, True
            fresh = words(text, size=30, color=color).move_to([STACK, 0.5, 0])
            if note:
                self.remove(note)
            self.add(fresh)
            note = fresh
            ahead = pointer.animate.move_to([left + SIDE * (k + 1.5), 1.42, 0])
            if letter == "c":
                self.play(ahead, cells[k][1].animate.set_color(AMBER), run_time=0.8)
            elif not middle:
                stack.append(plate(len(stack), letter))
                self.play(ahead, m.FadeIn(stack[-1]), run_time=0.7)
            else:
                self.play(ahead, m.FadeOut(stack.pop()), run_time=0.7)
            self.wait(0.25)
        self.remove(note)
        note = words("se acepta, sin adivinar nada", size=30, color=GREEN).move_to([STACK, 0.5, 0])
        self.play(m.FadeIn(note))
        self.wait(0.8)
        self.play(m.FadeOut(note), m.FadeOut(cells), m.FadeOut(pointer), m.FadeOut(walls), run_time=0.5)
        hard = m.VGroup(tex("w w^R", size=48).move_to([3.8, -0.2, 0]), words("sin la $c$, nada avisa", size=28, color=RED).move_to([3.8, -0.8, 0]))
        self.play(m.FadeIn(hard))
        ask = words("¿dónde está la mitad de $abba$?", size=30, color=AMBER).move_to([-3.5, 2.2, 0])
        self.play(m.FadeIn(ask))
        reasons = ["no hay nada que quitar", "arriba hay $a$ y llega $b$", "cada letra coincide", "arriba hay $b$ y llega $a$", "se acaba con la pila llena"]
        start, width = -6.4, 0.5
        for k, reason in enumerate(reasons):
            y = 1.35 - 0.85 * k
            good = k == 2
            color = GREEN if good else RED
            row = tape("abba", start, y, width, 32)
            for cell in row[:k]:
                cell[1].set_color(BLUE)
            cut = m.Line([start + width * k, y - 0.36, 0], [start + width * k, y + 0.36, 0], color=AMBER, stroke_width=8).set_z_index(4)
            self.play(m.FadeIn(row), m.FadeIn(cut), run_time=0.4)
            self.play(m.FadeIn(words(reason, size=28, color=color).move_to([-2.0, y, 0])), run_time=0.4)
            self.wait(0.25)
        guess = words("hay que probar todas las mitades", size=28, color=AMBER).move_to([3.8, -1.5, 0])
        never = words("ninguna máquina determinista lo logra", size=28, color=RED).move_to([3.8, -2.1, 0])
        self.play(m.FadeIn(guess))
        self.play(m.FadeIn(never))
        self.wait(1.3)
        end = words("Con una pila, poder adivinar sí da más lenguajes", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
