import manimgx as m
from style import Piece, Machine, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

MOVES = {("0", "a"): "1", ("0", "b"): "2", ("1", "a"): "0", ("1", "b"): "3", ("2", "a"): "3", ("2", "b"): "0", ("3", "a"): "2", ("3", "b"): "1"}


class Room(Piece):
    def construct(self):
        title = words("Siempre hay una flecha, y solo una", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        machine = Machine({"0": (-5.1, 1.5), "1": (-2.1, 1.5), "2": (-5.1, -1.1), "3": (-2.1, -1.1)}, radius=0.46)
        states = m.VGroup(*[machine.state(name, f"q_{name}", final=name == "0") for name in "0123"])
        self.play(m.FadeIn(title), m.FadeIn(states), m.FadeIn(machine.entry("0")))
        head = m.VGroup(tex(r"\delta", size=42).move_to([2.3, 2.05, 0]), tex("a", size=42, color=BLUE).move_to([3.9, 2.05, 0]), tex("b", size=42, color=ORANGE).move_to([5.5, 2.05, 0]))
        self.play(m.FadeIn(head), run_time=0.5)
        for k, name in enumerate("0123"):
            y = 1.45 - 0.55 * k
            glow = machine.glow(name)
            row = m.VGroup(tex(f"q_{name}", size=38).move_to([2.3, y, 0]), tex(f"q_{MOVES[(name, 'a')]}", size=38, color=BLUE).move_to([3.9, y, 0]), tex(f"q_{MOVES[(name, 'b')]}", size=38, color=ORANGE).move_to([5.5, y, 0]))
            out = [machine.edge(name, MOVES[(name, letter)], letter, 0.13, color=color, gap=0.24) for letter, color in (("a", BLUE), ("b", ORANGE))]
            self.play(m.FadeIn(glow), *[m.FadeIn(arrow) for arrow in out], m.FadeIn(row), run_time=0.7)
            self.wait(0.3)
            self.play(m.FadeOut(glow), run_time=0.2)
        means = words("$a$ cambia de columna y $b$ cambia de fila", size=28, color=MUTED).move_to([3.8, -0.95, 0])
        self.play(m.FadeIn(means))
        self.wait(0.6)
        verdicts = []
        for word, y in (("abba", -1.65), ("aba", -2.3)):
            glow = machine.glow("0")
            here = "0"
            trail = m.VGroup(tex("q_0", size=40))
            self.play(m.FadeIn(glow), run_time=0.4)
            spots = [-5.9 + 0.62 * k for k in range(2 * len(word) + 1)]
            trail.move_to([spots[0], -2.45, 0])
            self.play(m.FadeIn(trail), run_time=0.2)
            chain = [trail]
            for k, letter in enumerate(word):
                here = MOVES[(here, letter)]
                step = tex(rf"\xrightarrow{{{letter}}}", size=38, color=BLUE if letter == "a" else ORANGE).move_to([spots[2 * k + 1], -2.4, 0])
                place = tex(f"q_{here}", size=40).move_to([spots[2 * k + 2], -2.45, 0])
                chain += [step, place]
                self.play(glow.animate.move_to(machine.at(here)), m.FadeIn(step), m.FadeIn(place), run_time=0.65)
                self.wait(0.1)
            good = here == "0"
            line = m.VGroup(tex(rf"\hat{{\delta}}(q_0, {word}) = q_{here}", size=40, color=GREEN if good else RED).move_to([2.9, y, 0]), words("se acepta" if good else "se rechaza", size=28, color=GREEN if good else RED).move_to([5.8, y, 0]))
            verdicts.append(line)
            self.play(m.FadeIn(line))
            self.wait(0.7)
            if good:
                self.play(*[m.FadeOut(part) for part in chain], m.FadeOut(glow), run_time=0.4)
        what = words("acepta si las $a$ son pares y las $b$ también", size=28, color=GREEN).move_to([3.8, -3.0, 0])
        self.play(m.FadeIn(what))
        self.wait(1.2)
        end = words("Cada palabra tiene un solo camino", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
