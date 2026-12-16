import manimgx as m
from style import Piece, Machine, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

MOVES = {("1", "a"): "1", ("2", "b"): "3", ("3", "a"): "4"}
JUMPS = {"0": "12", "1": "5", "4": "5"}


def spread(group):
    found, queue = set(group), list(group)
    while queue:
        for state in JUMPS.get(queue.pop(), ""):
            if state not in found:
                found.add(state)
                queue.append(state)
    return sorted(found)


def braces(group):
    return r"\{" + ", ".join(group) + r"\}"


class Room(Piece):
    def construct(self):
        title = words("Flechas que no leen nada", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        pattern = tex("a^*", r"\mid", "ba", size=56).move_to([3.8, 2.05, 0])
        pattern[0].set_color(BLUE)
        pattern[2].set_color(ORANGE)
        self.play(m.FadeIn(title), m.FadeIn(pattern))
        machine = Machine({"0": (-5.8, 0.3), "1": (-3.3, 1.25), "2": (-4.5, -0.75), "3": (-3.2, -0.75), "4": (-1.9, -0.75), "5": (-0.7, 0.3)}, radius=0.38)
        top = m.VGroup(machine.state("1"), machine.loop("1", "a", color=BLUE))
        low = m.VGroup(machine.state("2"), machine.state("3"), machine.state("4"), machine.edge("2", "3", "b", color=ORANGE), machine.edge("3", "4", "a", color=ORANGE))
        small = words("un autómata pequeño para cada parte", size=28, color=MUTED).move_to([3.8, 1.3, 0])
        self.play(m.FadeIn(top), m.FadeIn(small))
        self.play(m.FadeIn(low))
        self.wait(0.7)
        ends = m.VGroup(machine.entry("0"), machine.state("0"), machine.state("5", final=True))
        glue = m.VGroup(*[machine.edge(a, b, r"\lambda", color=GREEN) for a, b in (("0", "1"), ("0", "2"), ("1", "5"), ("4", "5"))])
        joined = words("$\\lambda$ los une en uno solo", size=28, color=GREEN).move_to([3.8, 0.8, 0])
        self.play(m.FadeIn(ends), m.LaggedStart(*[m.FadeIn(part) for part in glue], lag_ratio=0.3), m.FadeIn(joined), run_time=1.6)
        self.wait(0.8)
        lights = m.VGroup(machine.glow("0"))
        self.play(m.FadeIn(lights), run_time=0.4)
        start = spread("0")
        wide = m.VGroup(*[machine.glow(state) for state in start])
        free = m.VGroup(words("antes de leer ya se está en", size=28, color=AMBER).move_to([3.0, 0.1, 0]), tex(braces(start), size=36, color=AMBER).move_to([6.0, 0.1, 0]))
        self.play(m.FadeOut(lights), m.FadeIn(wide), m.FadeIn(free))
        self.wait(1)
        lights = wide
        for word, y in (("ba", -0.85), ("aa", -1.55), ("b", -2.25)):
            group = start
            fresh = m.VGroup(*[machine.glow(state) for state in group])
            if word != "ba":
                self.play(m.FadeOut(lights), m.FadeIn(fresh), run_time=0.4)
                lights = fresh
            spelled = m.VGroup(*[tex(letter, size=56) for letter in word]).arrange(m.RIGHT, buff=0.15, aligned_edge=m.DOWN).move_to([-3.3, -2.25, 0])
            self.play(m.FadeIn(spelled), run_time=0.3)
            trail = [tex(braces(start), size=32)]
            for k, letter in enumerate(word):
                group = spread([MOVES[(state, letter)] for state in group if (state, letter) in MOVES])
                fresh = m.VGroup(*[machine.glow(state) for state in group])
                trail += [tex(rf"\xrightarrow{{{letter}}}", size=32, color=MUTED), tex(braces(group), size=32)]
                self.play(m.FadeOut(lights), m.FadeIn(fresh), spelled[k].animate.set_color(AMBER), run_time=0.7)
                lights = fresh
                self.wait(0.25)
            good = "5" in group
            color = GREEN if good else RED
            line = m.VGroup(*trail).arrange(m.RIGHT, buff=0.14)
            line.move_to([1.0 + line.width / 2, y, 0])
            trail[-1].set_color(color)
            verdict = words("sí" if good else "no", size=30, color=color).move_to([6.5, y, 0])
            self.play(m.FadeIn(line), m.FadeIn(verdict), run_time=0.6)
            self.wait(0.5)
            if word != "b":
                self.play(m.FadeOut(spelled), run_time=0.2)
        rule = words("se acepta si al final se puede estar en 5", size=28, color=MUTED).move_to([3.8, -2.95, 0])
        self.play(m.FadeIn(rule))
        self.wait(1.2)
        end = words("Con $\\lambda$ se cambia de estado sin gastar letras", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
