import manimgx as m
from style import Piece, Machine, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

LEFT, LEVEL, SIDE, COUNT = -6.5, 1.5, 0.68, 9
RULES = {("D", "0"): ("0", 1, "D"), ("D", "1"): ("1", 1, "D"), ("D", " "): (" ", -1, "A"), ("A", "1"): ("0", -1, "A"), ("A", "0"): ("1", 0, "F"), ("A", " "): ("1", 0, "F")}
BLANK = r"\sqcup"


def spot(k):
    return [LEFT + SIDE * (k + 0.5), LEVEL, 0]


def sign(symbol, color=INK):
    return tex(symbol if symbol != " " else BLANK, size=40, color=color if symbol != " " else MUTED)


class Room(Piece):
    def construct(self):
        title = words("Sumar uno en binario, casilla por casilla", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        cells = m.VGroup(*[m.Square(side_length=SIDE, color=MUTED, stroke_width=2).move_to(spot(k)) for k in range(COUNT)])
        machine = Machine({"D": (-5.6, -1.5), "A": (-3.4, -1.5), "F": (-1.2, -1.5)}, radius=0.46)
        diagram = m.VGroup(machine.entry("D"), machine.loop("D"), machine.edge("D", "A"), machine.loop("A"), machine.edge("A", "F"), machine.state("D"), machine.state("A"), machine.state("F", final=True))
        hints = m.VGroup(words("ir a la derecha", size=26, color=MUTED).move_to([-5.6, -2.35, 0]), words("llevar uno", size=26, color=MUTED).move_to([-3.4, -2.35, 0]), words("fin", size=26, color=MUTED).move_to([-1.2, -2.35, 0]))
        arrows = {1: r"\rightarrow", -1: r"\leftarrow", 0: r"\text{fin}"}
        rows = {}
        head_row = m.VGroup(*[words(text, size=26, color=MUTED).move_to([x, 2.1, 0]) for text, x in (("estado", 1.5), ("lee", 2.9), ("escribe", 4.3), ("sigue", 5.8))])
        for k, ((state, read), (write, move, follow)) in enumerate(RULES.items()):
            y = 1.5 - 0.55 * k
            rows[(state, read)] = m.VGroup(tex(state, size=36).move_to([1.5, y, 0]), sign(read).scale(0.9).move_to([2.9, y, 0]), sign(write).scale(0.9).move_to([4.3, y, 0]), tex(arrows[move] + (f"\\ {follow}" if move else ""), size=36).move_to([5.8, y, 0]))
        self.play(m.FadeIn(title), m.FadeIn(cells), m.FadeIn(diagram), m.FadeIn(hints))
        self.play(m.FadeIn(head_row), m.LaggedStart(*[m.FadeIn(row) for row in rows.values()], lag_ratio=0.15), run_time=1.2)
        self.wait(0.6)
        for run, (word, result) in enumerate((("1011", "11 + 1 = 12"), ("111", "7 + 1 = 8"))):
            start = 3
            belt = [" "] * COUNT
            for k, symbol in enumerate(word):
                belt[start + k] = symbol
            marks = [sign(symbol).move_to(spot(k)) for k, symbol in enumerate(belt)]
            head = m.Triangle(color=AMBER, fill_color=AMBER, fill_opacity=1, stroke_width=0).scale(0.17).move_to([spot(start)[0], LEVEL - 0.58, 0])
            glow = machine.glow("D")
            bar = m.Rectangle(width=5.9, height=0.5, color=AMBER, stroke_width=3).move_to([3.75, rows[("D", "1")].get_center()[1], 0])
            self.play(*[m.FadeIn(mark) for mark in marks], m.FadeIn(head), m.FadeIn(glow), m.FadeIn(bar), run_time=0.6)
            state, place, pace = "D", start, 0.4 if run == 0 else 0.26
            while state != "F":
                read = belt[place]
                write, move, follow = RULES[(state, read)]
                self.play(bar.animate.move_to([3.75, rows[(state, read)].get_center()[1], 0]), run_time=pace * 0.6)
                if write != read:
                    fresh = sign(write, GREEN).move_to(spot(place))
                    self.play(m.FadeOut(marks[place]), m.FadeIn(fresh), run_time=pace * 0.8)
                    marks[place] = fresh
                    belt[place] = write
                place += move
                state = follow
                self.play(head.animate.move_to([spot(place)[0], LEVEL - 0.58, 0]), glow.animate.move_to(machine.at(state)), run_time=pace)
            final = "".join(belt).strip()
            line = m.VGroup(tex(f"{word} \\ \\to \\ {final}", size=42), tex(result, size=36, color=GREEN)).arrange(m.RIGHT, buff=0.6).move_to([3.75, -2.2 - 0.65 * run, 0])
            self.play(m.FadeIn(line))
            self.wait(0.8)
            if run == 0:
                self.play(*[m.FadeOut(mark) for mark in marks], m.FadeOut(head), m.FadeOut(glow), m.FadeOut(bar), run_time=0.4)
        self.wait(0.4)
        end = words("Seis instrucciones suman uno a cualquier número", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
