import manimgx as m
from style import Piece, Machine, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

LINES = [("", "S"), ("a", "S"), ("ab", "I"), ("aba", "I"), ("abab", "S"), ("abab", "")]


class Room(Piece):
    def construct(self):
        title = words("Una gramática que escribe de izquierda a derecha", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        rules = m.VGroup(tex(r"S \to aS \mid bI \mid \lambda", size=46).move_to([3.8, 2.0, 0]), tex(r"I \to aI \mid bS", size=46).move_to([3.8, 1.3, 0]))
        shape = words("una letra y, al final, a lo sumo una variable", size=28, color=MUTED).move_to([3.8, 0.6, 0])
        self.play(m.FadeIn(title), m.FadeIn(rules), m.FadeIn(shape))
        self.wait(0.8)
        machine = Machine({"S": (-5.2, 0.9), "I": (-2.0, 0.9)}, radius=0.52)
        states = m.VGroup(machine.state("S", final=True, size=44), machine.state("I", size=44))
        self.play(m.FadeIn(states))
        pairs = [(r"S \to aS", machine.loop("S", "a")), (r"S \to bI", machine.edge("S", "I", "b", 0.16)), (r"I \to aI", machine.loop("I", "a")), (r"I \to bS", machine.edge("I", "S", "b", 0.16)), (r"S \to \lambda", machine.entry("S"))]
        note = None
        for formula, arrow in pairs[:4]:
            fresh = tex(formula, size=42, color=AMBER).move_to([-3.6, -0.75, 0])
            if note:
                self.remove(note)
            self.add(fresh)
            note = fresh
            self.play(m.FadeIn(arrow), run_time=0.7)
            self.wait(0.25)
        last = words("$S \\to \\lambda$: en $S$ se puede terminar", size=30, color=AMBER).move_to([-3.6, -0.75, 0])
        self.remove(note)
        self.play(m.FadeIn(last), m.FadeIn(pairs[4][1]))
        self.wait(0.8)
        self.play(m.FadeOut(last), run_time=0.3)
        glow = machine.glow("S")
        self.play(m.FadeIn(glow), run_time=0.4)
        for k, (done, variable) in enumerate(LINES):
            pieces = [part for part in (done, variable) if part]
            line = tex(*pieces, size=42)
            if variable:
                line[-1].set_color(AMBER)
            spot = [3.8, -0.2 - 0.52 * k, 0]
            row = m.VGroup(line.move_to(spot), *([tex(r"\Rightarrow", size=32, color=MUTED).move_to([2.2, spot[1], 0])] if k else []))
            moves = [m.FadeIn(row)]
            if variable:
                moves.append(glow.animate.move_to(machine.at(variable)))
            typed = tex(done, size=60, color=GREEN).move_to([-3.6, -1.7, 0]) if done else None
            if k and LINES[k - 1][0]:
                self.remove(shown)
            if typed:
                self.add(typed)
                shown = typed
            self.play(*moves, run_time=0.8)
            self.wait(0.3)
        meaning = words("palabras con un número par de $b$", size=30, color=GREEN).move_to([-3.6, -2.5, 0])
        self.play(m.FadeIn(meaning))
        self.wait(1.2)
        end = words("Cada variable de la gramática es un estado de la máquina", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
