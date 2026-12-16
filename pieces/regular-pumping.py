import manimgx as m
from style import Piece, Machine, flight, tape, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK


class Room(Piece):
    def construct(self):
        title = words("Tres estados no pueden contar hasta tres", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        guess = words("supongamos que esta máquina reconoce $a^n b^n$", size=28).move_to([3.8, 2.1, 0])
        machine = Machine({"0": (-5.9, 0.35), "1": (-3.9, 0.35), "2": (-1.7, 0.35)}, radius=0.46)
        parts = m.VGroup(machine.entry("0", 225), machine.edge("0", "1", "a"), machine.edge("1", "2", "a", 0.22), machine.edge("2", "1", "a", 0.22), *[machine.state(name) for name in "012"])
        rest = flight([[-3.9, -0.2 - 0.05 * k, 0] for k in range(23)], MUTED)
        goal = words("con $bbb$ llega a aceptar", size=28, color=GREEN).move_to([-3.9, -1.65, 0])
        self.play(m.FadeIn(title), m.FadeIn(guess), m.FadeIn(parts))
        left = -3.9 - 0.31 * 6
        cells = tape("aaabbb", left, 2.0)
        pointer = m.Triangle(color=AMBER, fill_color=AMBER, fill_opacity=1, stroke_width=0).scale(0.13).move_to([left + 0.31, 1.52, 0])
        glow = machine.glow("0")
        self.play(m.FadeIn(cells), m.FadeIn(pointer), m.FadeIn(glow))
        visits = m.VGroup(words("estados visitados", size=28, color=MUTED).move_to([2.4, 1.4, 0]))
        self.play(m.FadeIn(visits))
        marks = [tex("0", size=44).move_to([4.4, 1.4, 0])]
        self.play(m.FadeIn(marks[0]), run_time=0.3)
        for k, state in enumerate("121"):
            mark = tex(state, size=44, color=AMBER if state == "1" else INK).move_to([4.95 + 0.55 * k, 1.4, 0])
            marks.append(mark)
            self.play(glow.animate.move_to(machine.at(state)), pointer.animate.move_to([left + 0.62 * (k + 1.5), 1.52, 0]), m.FadeIn(mark), run_time=0.8)
            self.wait(0.2)
        again = words("4 visitas y 3 estados: el 1 se repite", size=28, color=AMBER).move_to([3.8, 0.8, 0])
        self.play(m.FadeIn(again))
        self.play(m.FadeIn(rest), m.FadeIn(goal), pointer.animate.move_to([left + 0.62 * 6.3, 1.52, 0]))
        self.wait(0.6)
        split = tex("a", r"\,", "aa", r"\,", "bbb", size=52).move_to([3.8, 0.05, 0])
        split[0].set_color(BLUE)
        split[2].set_color(AMBER)
        split[4].set_color(GREEN)
        tags = m.VGroup(*[tex(name, size=34, color=color).move_to([split[k].get_center()[0], -0.45, 0]) for name, k, color in (("x", 0, BLUE), ("y", 2, AMBER), ("z", 4, GREEN))])
        self.play(m.FadeIn(split), m.FadeIn(tags))
        self.wait(0.6)
        lines = [("sin la vuelta", "abbb", 0, -1.15), ("con dos vueltas", "aaaaabbb", 2, -1.75)]
        for reason, word, turns, y in lines:
            self.play(glow.animate.move_to(machine.at("0")), run_time=0.4)
            self.play(glow.animate.move_to(machine.at("1")), run_time=0.4)
            for _ in range(turns):
                self.play(glow.animate.move_to(machine.at("2")), run_time=0.35)
                self.play(glow.animate.move_to(machine.at("1")), run_time=0.35)
            row = m.VGroup(words(reason, size=28, color=MUTED).move_to([1.9, y, 0]), tex(word, size=42, color=RED).move_to([4.0, y, 0]), words("también", size=28, color=RED).move_to([5.9, y, 0]))
            self.play(m.FadeIn(row))
            self.wait(0.5)
        clash = words("las acepta, aunque no son $a^n b^n$: contradicción", size=28, color=RED).move_to([3.8, -2.45, 0])
        self.play(m.FadeIn(clash))
        more = words("si hay más estados, basta una palabra más larga", size=28, color=MUTED).move_to([-3.6, -3.1, 0])
        self.play(m.FadeIn(more))
        self.wait(1.3)
        end = words("Toda palabra larga da una vuelta, y la vuelta se puede repetir", size=34).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
