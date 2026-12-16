from itertools import product
import manimgx as m
from style import Piece, Machine, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

ALARM = {(1, 1): 0.95, (1, 0): 0.94, (0, 1): 0.29, (0, 0): 0.001}


def joint(r, t, a, j, k):
    chance = (0.001 if r else 0.999) * (0.002 if t else 0.998)
    for happens, odds in ((a, ALARM[(r, t)]), (j, 0.9 if a else 0.05), (k, 0.7 if a else 0.01)):
        chance *= odds if happens else 1 - odds
    return chance


class Room(Piece):
    def construct(self):
        title = words("Una alarma, dos causas y dos vecinos", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        net = Machine({"R": (-5.2, 1.75), "T": (-1.9, 1.75), "A": (-3.55, 0.15), "J": (-5.2, -1.45), "M": (-1.9, -1.45)}, radius=0.42)
        names = {"R": ("robo", -6.15, 1.75), "T": ("terremoto", -0.75, 1.75), "A": ("alarma", -4.65, 0.15), "J": ("John", -6.1, -1.45), "M": ("María", -0.98, -1.45)}
        self.play(m.FadeIn(title), *[m.FadeIn(net.state(name)) for name in "RTAJM"], *[m.FadeIn(words(text, size=26, color=MUTED).move_to([x, y, 0])) for text, x, y in names.values()])
        self.play(m.LaggedStart(*[m.FadeIn(net.edge(a, b)) for a, b in (("R", "A"), ("T", "A"), ("A", "J"), ("A", "M"))], lag_ratio=0.3), run_time=1.2)
        law = words("cada variable depende solo de sus padres", size=28).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(law))

        def small(text, x, y):
            return tex(text, size=26, color=BLUE).move_to([x, y, 0])

        tables = [m.VGroup(small("P(+r) = 0.001", -5.2, 2.42)), m.VGroup(small("P(+t) = 0.002", -1.9, 2.42)),
                  m.VGroup(*[small(rf"{'+' if r else '-'}r, {'+' if t else '-'}t: \ {odds}", -1.35, 0.65 - 0.33 * k) for k, ((r, t), odds) in enumerate(ALARM.items())]),
                  m.VGroup(small(r"+a: \ 0.90", -5.2, -2.15), small(r"-a: \ 0.05", -5.2, -2.5)), m.VGroup(small(r"+a: \ 0.70", -1.9, -2.15), small(r"-a: \ 0.01", -1.9, -2.5))]
        self.play(m.LaggedStart(*[m.FadeIn(table) for table in tables], lag_ratio=0.35), run_time=1.8)
        self.wait(0.8)
        ask = words("suena sin motivo y los dos llaman:", size=28, color=MUTED).move_to([3.8, 1.45, 0])
        self.play(m.FadeIn(ask))
        factors = [("R", "P(-r)", "0.999"), ("T", "P(-t)", "0.998"), ("A", r"P(+a \mid -r, -t)", "0.001"), ("J", r"P(+j \mid +a)", "0.90"), ("M", r"P(+m \mid +a)", "0.70")]
        glow = None
        for k, (name, text, number) in enumerate(factors):
            fresh = net.glow(name)
            y = 0.95 - 0.42 * k
            row = m.VGroup(tex(text, size=34).move_to([2.9, y, 0]), tex(number, size=34, color=BLUE).move_to([5.6, y, 0]))
            self.play(m.FadeIn(fresh), m.FadeIn(row), *([m.FadeOut(glow)] if glow else []), run_time=0.6)
            glow = fresh
            self.wait(0.3)
        total = joint(0, 0, 1, 1, 1)
        bar = m.Line([1.6, -1.0, 0], [6.3, -1.0, 0], color=MUTED, stroke_width=2)
        result = m.VGroup(words("el producto", size=28, color=GREEN).move_to([2.9, -1.3, 0]), tex(f"{total:.5f}", size=36, color=GREEN).move_to([5.6, -1.3, 0]))
        self.play(m.FadeOut(glow), m.FadeIn(bar), m.FadeIn(result))
        self.wait(0.8)
        seen = sum(joint(1, t, a, 1, 1) for t, a in product((0, 1), repeat=2))
        every = sum(joint(r, t, a, 1, 1) for r, t, a in product((0, 1), repeat=3))
        lights = m.VGroup(net.glow("J"), net.glow("M"), net.glow("R", ORANGE))
        back = m.VGroup(words("y al revés: si los dos llaman,", size=28, color=ORANGE).move_to([3.8, -1.95, 0]), tex(rf"P(+r \mid +j, +m) = {seen / every:.3f}", size=40, color=ORANGE).move_to([3.8, -2.5, 0]))
        self.play(m.FadeIn(lights), m.FadeIn(back))
        self.wait(1)
        size = words("la tabla completa pide 31 números, la red 10", size=28, color=AMBER).move_to([-3.5, -3.1, 0])
        self.play(m.FadeIn(size))
        self.wait(1.4)
        end = words("Con cinco tablas pequeñas se arma la grande", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
