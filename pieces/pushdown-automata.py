import manimgx as m
from style import Piece, Machine, tape, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

STACK, BASE = -0.95, -2.75


def plate(k):
    spot = [STACK, BASE + 0.27 + 0.54 * k, 0]
    return m.VGroup(m.Rectangle(width=0.95, height=0.48, color=BLUE, fill_color=BLUE, fill_opacity=0.6, stroke_width=2).move_to(spot), tex("A", size=32).move_to(spot))


class Room(Piece):
    def construct(self):
        title = words("Contar con una pila", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        machine = Machine({"p": (-5.8, -0.95), "q": (-2.8, -0.95)}, radius=0.46)
        parts = m.VGroup(machine.entry("p", 225), machine.state("p"), machine.state("q", final=True), machine.loop("p", r"a: \text{ pone } A", size=30), machine.edge("p", "q", r"b: \text{ quita } A", size=28), machine.loop("q", r"b: \text{ quita } A", size=30))
        walls = m.VMobject(color=MUTED, stroke_width=4).set_points_as_corners([[STACK - 0.58, BASE + 2.4, 0], [STACK - 0.58, BASE, 0], [STACK + 0.58, BASE, 0], [STACK + 0.58, BASE + 2.4, 0]])
        label = words("pila", size=28, color=MUTED).move_to([STACK, BASE - 0.3, 0])
        goal = tex(r"L = \{ a^n b^n \mid n \ge 1 \}", size=46).move_to([3.8, 2.0, 0])
        self.play(m.FadeIn(title), m.FadeIn(parts), m.FadeIn(walls), m.FadeIn(label), m.FadeIn(goal))
        why = words("con estados no alcanza: $n$ no tiene tope", size=28, color=MUTED).move_to([3.8, 1.35, 0])
        self.play(m.FadeIn(why))
        self.wait(0.8)
        glow = machine.glow("p")
        verdicts = {"aaabbb": ("se acabó la palabra y la pila está vacía", GREEN, 0.35), "aabbb": ("sobra una $b$ y no hay nada que quitar", RED, -0.95), "aaab": ("se acabó la palabra y quedan dos $A$", RED, -2.25)}
        for word, (reason, color, level) in verdicts.items():
            left = -3.6 - 0.31 * len(word)
            cells = tape(word, left, 1.95)
            pointer = m.Triangle(color=AMBER, fill_color=AMBER, fill_opacity=1, stroke_width=0).scale(0.13).move_to([left + 0.31, 1.47, 0])
            glow.move_to(machine.at("p"))
            self.play(m.FadeIn(cells), m.FadeIn(pointer), m.FadeIn(glow), run_time=0.5)
            stack, pace = [], 0.5 if word == "aaabbb" else 0.35
            for k, letter in enumerate(word):
                ahead = pointer.animate.move_to([left + 0.62 * (k + 1.5), 1.47, 0])
                if letter == "a":
                    fresh = plate(len(stack)).shift([0, 0.5, 0])
                    stack.append(fresh)
                    self.add(fresh)
                    self.play(fresh.animate.shift([0, -0.5, 0]), ahead, run_time=pace)
                elif stack:
                    gone = stack.pop()
                    self.play(m.FadeOut(gone), glow.animate.move_to(machine.at("q")), ahead, run_time=pace)
                else:
                    self.play(cells[k][1].animate.set_color(RED), glow.animate.set_color(RED), run_time=pace)
                self.wait(0.12)
            line = m.VGroup(tex(word, size=44, color=color).move_to([3.8, level, 0]), words(reason, size=28, color=color).move_to([3.8, level - 0.5, 0]))
            self.play(m.FadeIn(line))
            self.wait(0.7)
            if word != "aaab":
                self.play(m.FadeOut(cells), m.FadeOut(pointer), m.FadeOut(glow), run_time=0.4)
                glow = machine.glow("p")
        end = words("La pila recuerda cuántas $a$ faltan por emparejar", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
