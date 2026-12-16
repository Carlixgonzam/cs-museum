import math
import random
import manimgx as m
from style import Piece, tex, words, blend, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

HUMPS = [(1.1, 1.7, 0.7), (1.2, 4.2, 0.7), (1.9, 7.2, 0.8), (0.8, 9.2, 0.45), (1.2, 6.6, 3.4)]
TOP, STEPS, HOT = 7.18, 160, 1.2


def height(x):
    return sum(a * math.exp(-((x - c) / w) ** 2) for a, c, w in HUMPS)


def walk(seed, steps=STEPS):
    dice, x, path = random.Random(seed), 0.9, [(0.9, HOT, False)]
    for turn in range(steps):
        heat = HOT * (1 - turn / steps) ** 2 + 0.005
        near = min(max(x + dice.gauss(0, 0.7), 0), 10)
        change = height(near) - height(x)
        worse = False
        if change > 0 or dice.random() < math.exp(change / heat):
            worse, x = change < 0, near
        path.append((x, heat, worse))
    return path


def spot(x, lift=0.0):
    return [-6.6 + 0.6 * x, -1.35 + 1.02 * height(x) + lift, 0]


class Room(Piece):
    def construct(self):
        title = words("Aceptar a veces un paso peor", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        curve = [spot(k / 20) for k in range(201)]
        hill = m.Polygon(*curve, [-0.6, -1.5, 0], [-6.6, -1.5, 0], color=DIM, fill_color=DIM, fill_opacity=0.6, stroke_width=0)
        ridge = m.VMobject(color=MUTED, stroke_width=4).set_points_as_corners(curve)
        self.play(m.FadeIn(title), m.FadeIn(hill), m.FadeIn(ridge))
        x = 0.9
        climber = m.Dot(spot(x, 0.13), radius=0.13, color=RED).set_z_index(4)
        plain = words("subir siempre: se queda en el primer pico", size=28, color=RED).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(climber), m.FadeIn(plain), run_time=0.6)
        while height(x + 0.12) > height(x):
            x += 0.12
            self.play(climber.animate.move_to(spot(x, 0.13)), run_time=0.14)
        self.wait(0.6)
        rule = m.VGroup(words("recocido: si el paso mejora, se da;", size=28, color=AMBER).move_to([3.8, 1.4, 0]), words("si empeora, se da con probabilidad", size=28, color=AMBER).move_to([3.8, 0.95, 0]), tex(r"e^{\Delta E / T}", size=54, color=AMBER).move_to([3.8, 0.3, 0]))
        self.play(m.FadeIn(rule))
        self.wait(0.6)
        path = walk(5)
        ball = m.Dot(spot(path[0][0], 0.13), radius=0.14, color=AMBER).set_z_index(5)
        back = m.Rectangle(width=4.2, height=0.28, color=MUTED, stroke_width=2).move_to([-3.6, -2.35, 0])
        bar, sign = m.VGroup(), m.VGroup()

        def gauge(heat):
            nonlocal bar, sign
            share = max(heat / HOT, 0.004)
            self.remove(bar, sign)
            bar = m.Rectangle(width=4.2 * share, height=0.28, color=blend((BLUE, ORANGE, RED), min(share, 1)), fill_color=blend((BLUE, ORANGE, RED), min(share, 1)), fill_opacity=0.9, stroke_width=0).move_to([-5.7 + 2.1 * share, -2.35, 0])
            sign = tex(f"T = {heat:.2f}", size=34).move_to([-3.6, -1.85, 0])
            self.add(bar, sign)

        gauge(HOT)
        self.play(m.FadeIn(ball), m.FadeIn(back), run_time=0.5)
        notes = {4: ("caliente: casi cualquier paso vale", RED, -0.45), 70: ("tibio: ya le cuesta bajar", ORANGE, -0.95), 120: ("frío: solo sube", BLUE, -1.45)}
        for turn, (x, heat, worse) in enumerate(path[1:], 1):
            gauge(heat)
            extra = []
            if turn in notes:
                text, color, y = notes[turn]
                extra.append(m.FadeIn(words(text, size=28, color=color).move_to([3.8, y, 0])))
            self.play(ball.animate.move_to(spot(x, 0.14)), *extra, run_time=0.4 if extra else 0.07)
        self.play(ball.animate.move_to(spot(TOP, 0.14)).set_color(GREEN), run_time=0.4)
        tries = [sum(abs(walk(seed, steps)[-1][0] - TOP) < 0.5 for seed in range(1000)) for steps in (STEPS, 400)]
        result = m.VGroup(words(f"de 1000 intentos, {tries[0]} llegan a la cima;", size=28, color=GREEN).move_to([3.8, -2.15, 0]), words(f"enfriando más despacio, {tries[1]}", size=28, color=GREEN).move_to([3.8, -2.6, 0]))
        self.play(m.FadeIn(result))
        self.wait(1.4)
        end = words("Bajar un poco al comienzo permite subir más al final", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
