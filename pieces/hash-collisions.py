import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

KEYS = [26, 15, 37, 5, 16, 21]
SIZE, SIDE, LEFT = 11, 0.56, -6.35
TOP, LOW = 1.2, -2.15


class Room(Piece):
    def construct(self):
        title = words("Dos llaves para la misma casilla", size=36, color=MUTED).to_edge(m.UP, buff=0.5)

        def x(k):
            return LEFT + SIDE * k

        def table(y):
            cells = [m.Square(side_length=SIDE, color=MUTED, stroke_width=2.5).move_to([x(k), y, 0]) for k in range(SIZE)]
            return m.VGroup(*cells), m.VGroup(*[tex(str(k), size=22, color=MUTED).move_to([x(k), y + 0.45, 0]) for k in range(SIZE)])

        upper, lower = table(TOP), table(LOW)
        names = [words("una lista en cada casilla", size=26, color=BLUE).move_to([-3.55, TOP + 0.95, 0]), words("o la siguiente que esté libre", size=26, color=ORANGE).move_to([-3.55, LOW + 0.95, 0])]
        formula = tex(r"h(k) = k \bmod 11", size=46).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(formula), *[m.FadeIn(part) for part in (*upper, *lower, *names)])
        self.wait(0.4)
        chains, slots, looks = {}, {}, {}

        def ball(key, color):
            return m.VGroup(m.Square(side_length=0.46, color=color, fill_color=color, fill_opacity=0.45, stroke_width=2), tex(str(key), size=28)).set_z_index(3)

        for turn, key in enumerate(KEYS):
            home = key % SIZE
            pace = 0.6 if turn < 3 else 0.45
            sign = tex(f"h({key}) = {home}", size=42, color=AMBER).move_to([3.8, 1.35, 0])
            glow = [m.Square(side_length=SIDE, color=AMBER, stroke_width=5).move_to([x(home), y, 0]).set_z_index(4) for y in (TOP, LOW)]
            self.play(m.FadeIn(sign), *[m.FadeIn(one) for one in glow], run_time=pace * 0.7)
            depth = len(chains.setdefault(home, []))
            chains[home].append(key)
            first = ball(key, BLUE).move_to([x(home), TOP - 0.58 * depth, 0])
            extra = [m.Line([x(home), TOP - 0.58 * depth + 0.36, 0], [x(home), TOP - 0.58 * depth + 0.22, 0], color=INK, stroke_width=3)] if depth else []
            self.play(m.FadeIn(first), *[m.FadeIn(line) for line in extra], run_time=pace * 0.7)
            spot, tries = home, 1
            while spot in slots:
                spot, tries = (spot + 1) % SIZE, tries + 1
                self.play(glow[1].animate.move_to([x(spot), LOW, 0]), run_time=pace * 0.45)
            slots[spot], looks[key] = key, tries
            self.play(m.FadeIn(ball(key, ORANGE).move_to([x(spot), LOW, 0])), run_time=pace * 0.7)
            self.play(m.FadeOut(sign), *[m.FadeOut(one) for one in glow], run_time=pace * 0.5)
        hunt = words("buscar el 16, que va en la casilla 5:", size=28, color=MUTED).move_to([3.8, 1.35, 0])
        line = chains[16 % SIZE].index(16) + 1
        counts = m.VGroup(
            words(f"en las listas se miran {line}", size=28, color=BLUE).move_to([3.8, 0.8, 0]),
            words(f"en fila se miran {looks[16]}", size=28, color=ORANGE).move_to([3.8, 0.3, 0]),
        )
        rings = [m.Square(side_length=0.56, color=AMBER, stroke_width=5).move_to([x(5), TOP - 0.58 * k, 0]).set_z_index(5) for k in range(line)]
        steps = [m.Square(side_length=0.56, color=AMBER, stroke_width=5).move_to([x(5 + k), LOW, 0]).set_z_index(5) for k in range(looks[16])]
        self.play(m.FadeIn(hunt))
        self.play(m.LaggedStart(*[m.FadeIn(ring) for ring in rings], lag_ratio=0.7), m.FadeIn(counts[0]), run_time=0.9)
        self.play(m.LaggedStart(*[m.FadeIn(ring) for ring in steps], lag_ratio=0.7), m.FadeIn(counts[1]), run_time=1.3)
        cluster = words("los ocupados se van pegando", size=28, color=RED).move_to([3.8, -0.4, 0])
        self.play(m.FadeIn(cluster))
        self.wait(0.9)
        full = m.VGroup(
            words("encontrar una llave con la tabla al 90\\%", size=28).move_to([3.8, -1.3, 0]),
            words("pide mirar, en promedio:", size=28).move_to([3.8, -1.8, 0]),
            words("1.45 nodos en las listas", size=28, color=BLUE).move_to([3.8, -2.35, 0]),
            words("5.5 casillas en fila", size=28, color=ORANGE).move_to([3.8, -2.85, 0]),
        )
        self.play(m.FadeIn(full))
        self.wait(1.6)
        end = words("Las colisiones no se evitan: se decide dónde poner lo que choca", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
