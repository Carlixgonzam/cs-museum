import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

NAMES = ["ROMA", "AMOR", "RAMO", "MORA", "OMAR"]
BASE, SIZE, SIDE, LEFT = 37, 11, 0.56, -6.3


def digits(name):
    return [ord(letter) - 64 for letter in name]


def polynomial(name):
    total = 0
    for value in digits(name):
        total = total * BASE + value
    return total


class Room(Piece):
    def construct(self):
        title = words("Volver una palabra un número de casilla", size=36, color=MUTED).to_edge(m.UP, buff=0.5)

        def x(k):
            return LEFT + SIDE * k

        def table(y):
            return m.VGroup(*[m.Square(side_length=SIDE, color=MUTED, stroke_width=2.5).move_to([x(k), y, 0]) for k in range(SIZE)], *[tex(str(k), size=24, color=MUTED).move_to([x(k), y - 0.45, 0]) for k in range(SIZE)])

        def chip(name, color):
            return words(name, size=24, color=color)

        step = words("1. cada letra es un número: A = 1, B = 2", size=28).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(step))
        word = [words(letter, size=54).move_to([-4.7 + 0.8 * k, 1.75, 0]) for k, letter in enumerate("ROMA")]
        codes = [tex(str(value), size=36, color=BLUE).move_to([-4.7 + 0.8 * k, 1.15, 0]) for k, value in enumerate(digits("ROMA"))]
        self.play(*[m.FadeIn(letter) for letter in word], run_time=0.5)
        self.play(*[m.FadeIn(code) for code in codes], run_time=0.5)
        add = words("si solo se suman: $18 + 15 + 13 + 1 = 47$", size=28, color=RED).move_to([3.8, 1.4, 0])
        self.play(m.FadeIn(add))
        self.wait(0.4)
        upper, lower = -0.15, -2.35
        first = table(upper)
        self.play(m.FadeIn(first), run_time=0.4)
        spot = 47 % SIZE
        listed = [chip(name, RED).move_to([-3.5 + 1.15 * (k - 2), upper + 0.6, 0]) for k, name in enumerate(NAMES)]
        self.play(*[m.FadeIn(one) for one in listed], run_time=0.4)
        box = m.Square(side_length=SIDE, color=RED, fill_color=RED, fill_opacity=0.5, stroke_width=4).move_to([x(spot), upper, 0])
        for name, one in zip(NAMES, listed):
            assert sum(digits(name)) == 47
            self.play(m.Transform(one.copy(), m.Dot([x(spot), upper, 0], radius=0.07, color=RED)), run_time=0.25)
        crash = words("las 5 palabras caen en la casilla 3", size=28, color=RED).move_to([3.8, 0.95, 0])
        self.play(m.FadeIn(box), m.FadeIn(crash))
        self.wait(1)
        order = m.VGroup(
            words("que cuente también la posición:", size=28, color=GREEN).move_to([3.8, 0.2, 0]),
            tex(rf"18 \cdot {BASE}^3 + 15 \cdot {BASE}^2 + 13 \cdot {BASE} + 1", size=36, color=GREEN).move_to([3.8, -0.3, 0]),
        )
        self.play(m.FadeIn(order))
        self.wait(0.6)
        second = table(lower)
        squeeze = words("2. se comprime al tamaño de la tabla", size=28).move_to([3.8, -1.05, 0])
        self.play(m.FadeIn(second), m.FadeIn(squeeze))
        shown, places = None, set()
        for k, name in enumerate(NAMES):
            value = polynomial(name)
            spot = value % SIZE
            places.add(spot)
            line = tex(rf"\mathrm{{{name}}}: \ {value:,} \bmod {SIZE} = {spot}".replace(",", r"\,"), size=36, color=GREEN).move_to([3.8, -1.6, 0])
            if shown:
                self.remove(shown)
            self.add(line)
            shown = line
            box = m.Square(side_length=SIDE, color=GREEN, fill_color=GREEN, fill_opacity=0.35, stroke_width=4).move_to([x(spot), lower, 0])
            tag = chip(name, GREEN).rotate(m.PI / 2).move_to([x(spot), lower + 0.72, 0])
            self.play(m.FadeIn(box), m.FadeIn(tag), run_time=0.45)
            self.wait(0.45)
        assert len(places) == len(NAMES)
        apart = words("cinco palabras, cinco casillas", size=28, color=GREEN).move_to([3.8, -2.15, 0])
        self.play(m.FadeIn(apart))
        tail = words("(a veces chocan, pero ya no por costumbre)", size=28, color=MUTED).move_to([3.8, -2.7, 0])
        self.play(m.FadeIn(tail))
        self.wait(1.5)
        end = words("Una buena función reparte las llaves como si fuera al azar", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
