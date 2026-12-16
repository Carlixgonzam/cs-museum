import manimgx as m
from style import Piece, Machine, tape, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK


class Room(Piece):
    def construct(self):
        title = words("Una máquina que solo recuerda un residuo", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        machine = Machine({"0": (-5.5, -0.5), "1": (-3.4, -0.5), "2": (-1.3, -0.5)}, radius=0.46)
        states = m.VGroup(machine.state("0", final=True), machine.state("1"), machine.state("2"))
        arrows = m.VGroup(machine.entry("0", 225), machine.loop("0", "0"), machine.edge("0", "1", "1", 0.2), machine.edge("1", "0", "1", 0.2),
                          machine.edge("1", "2", "0", 0.2), machine.edge("2", "1", "0", 0.2), machine.loop("2", "1"))
        task = words("¿el número en binario es múltiplo de 3?", size=30).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(states), m.FadeIn(task))
        self.play(m.LaggedStart(*[m.FadeIn(arrow) for arrow in arrows], lag_ratio=0.2), run_time=1.6)
        note = words("cada estado es el residuo al dividir por 3", size=28, color=MUTED).move_to([3.8, 1.5, 0])
        rule = tex(r"r \ \longrightarrow \ 2r + \text{bit} \pmod 3", size=40, color=AMBER).move_to([3.8, 0.75, 0])
        self.play(m.FadeIn(note), m.FadeIn(rule))
        self.wait(0.8)
        glow = machine.glow("0")
        shown = None
        for word, pace in (("10101", 0.75), ("1011", 0.6)):
            left = -3.4 - 0.31 * len(word)
            cells = tape(word, left, 1.75)
            pointer = m.Triangle(color=AMBER, fill_color=AMBER, fill_opacity=1, stroke_width=0).scale(0.13).move_to([left + 0.31, 1.25, 0])
            glow.move_to(machine.at("0"))
            extras = [m.FadeOut(shown)] if shown else []
            self.play(m.FadeIn(cells), m.FadeIn(pointer), m.FadeIn(glow), *extras, run_time=0.6)
            value, report = 0, None
            for k, bit in enumerate(word):
                value = 2 * value + int(bit)
                fresh = m.VGroup(words("leído", size=28, color=MUTED).move_to([1.7, -0.3, 0]), tex(word[:k + 1], size=42).move_to([3.4, -0.3, 0]), tex(f"= {value}", size=42).move_to([5.1, -0.3, 0]),
                                 words("residuo", size=28, color=MUTED).move_to([1.7, -1.0, 0]), tex(str(value % 3), size=46, color=AMBER).move_to([3.4, -1.0, 0]))
                if report:
                    self.remove(report)
                self.add(fresh)
                report = fresh
                self.play(glow.animate.move_to(machine.at(str(value % 3))), pointer.animate.move_to([left + 0.62 * min(k + 1.5, len(word)), 1.25, 0]), run_time=pace)
                self.wait(0.2)
            good = value % 3 == 0
            verdict = words(f"${value}$ es múltiplo de 3: se acepta" if good else f"${value}$ no es múltiplo de 3: se rechaza", size=30, color=GREEN if good else RED).move_to([3.8, -2.0 if good else -2.6, 0])
            self.play(m.FadeIn(verdict))
            self.wait(0.9)
            shown = m.VGroup(cells, pointer, report) if good else None
        end = words("Tres estados bastan para números de cualquier tamaño", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
