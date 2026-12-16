import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

BELT = "1011010"
LEFT, SIDE, LEVEL = -3.5 - 3.5 * 0.68, 0.68, 1.9
STACKS, BASE = (-5.0, -2.0), -2.35


def seat(side, k):
    return [STACKS[side], BASE + 0.27 + 0.48 * k, 0]


def plate(side, k, symbol):
    color = (BLUE, ORANGE)[side]
    return m.VGroup(m.Rectangle(width=0.95, height=0.43, color=color, fill_color=color, fill_opacity=0.55, stroke_width=2).move_to(seat(side, k)), tex(symbol, size=32).move_to(seat(side, k)))


class Room(Piece):
    def construct(self):
        title = words("Una cinta hecha con dos pilas", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        place = 3
        boxes = [m.Square(side_length=SIDE, color=BLUE if k < place else ORANGE, fill_color=BLUE if k < place else ORANGE, fill_opacity=0.35, stroke_width=3).move_to([LEFT + SIDE * (k + 0.5), LEVEL, 0]) for k in range(7)]
        signs = [tex(symbol, size=38).move_to([LEFT + SIDE * (k + 0.5), LEVEL, 0]).set_z_index(3) for k, symbol in enumerate(BELT)]
        pointer = m.Triangle(color=AMBER, fill_color=AMBER, fill_opacity=1, stroke_width=0).scale(0.15).move_to([LEFT + SIDE * (place + 0.5), LEVEL - 0.55, 0])
        self.play(m.FadeIn(title), *[m.FadeIn(part) for part in (*boxes, *signs)], m.FadeIn(pointer))
        cut = words("se corta la cinta donde está la cabeza", size=28).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(cut))
        walls = m.VGroup(*[m.VMobject(color=MUTED, stroke_width=4).set_points_as_corners([[x - 0.58, BASE + 2.6, 0], [x - 0.58, BASE, 0], [x + 0.58, BASE, 0], [x + 0.58, BASE + 2.6, 0]]) for x in STACKS])
        self.play(m.FadeIn(walls))
        stacks = ([], [])
        for k in range(place):
            stacks[0].append((plate(0, k, BELT[k]), BELT[k]))
        for k, symbol in enumerate(reversed(BELT[place:])):
            stacks[1].append((plate(1, k, symbol), symbol))
        both = m.VGroup(words("lo de la izquierda, en una pila", size=28, color=BLUE).move_to([3.8, 1.5, 0]), words("y el resto, en la otra", size=28, color=ORANGE).move_to([3.8, 1.0, 0]))
        self.play(m.LaggedStart(*[m.FadeIn(item) for item, _ in (*stacks[0], *stacks[1])], lag_ratio=0.15), m.FadeIn(both), run_time=1.5)
        value = None

        def count():
            nonlocal value
            digits = "".join(symbol for _, symbol in stacks[0])
            fresh = tex(f"{digits}_2 = {int(digits, 2)}", size=38, color=GREEN).move_to([-5.0, BASE - 0.45, 0])
            if value:
                self.remove(value)
            self.add(fresh)
            value = fresh

        def move(step, pace):
            nonlocal place
            source, target = (1, 0) if step > 0 else (0, 1)
            item, symbol = stacks[source].pop()
            crossing = place if step > 0 else place - 1
            place += step
            fresh = plate(target, len(stacks[target]), symbol)
            stacks[target].append((fresh, symbol))
            color = (BLUE, ORANGE)[target]
            lift = fresh.copy().shift([0, 0.9, 0])
            self.play(m.FadeOut(item, shift=[0, 0.6, 0]), m.FadeIn(lift), pointer.animate.shift([SIDE * step, 0, 0]), boxes[crossing].animate.set_color(color).set_fill(color, 0.35), run_time=pace)
            self.remove(lift)
            self.add(fresh)
            fresh.shift([0, 0.9, 0])
            self.play(fresh.animate.shift([0, -0.9, 0]), run_time=pace * 0.7)

        rule = words("mover la cabeza pasa un símbolo de una a otra", size=28, color=AMBER).move_to([3.8, 0.25, 0])
        self.play(m.FadeIn(rule))
        move(1, 0.7)
        self.wait(0.3)
        move(1, 0.6)
        self.wait(0.2)
        move(-1, 0.6)
        move(-1, 0.6)
        self.wait(0.5)
        number = words("y una pila es un número en binario", size=28, color=GREEN).move_to([3.8, -0.5, 0])
        count()
        self.play(m.FadeIn(number))
        self.wait(0.5)
        steps = m.VGroup(m.VGroup(words("poner un 1", size=28, color=MUTED).move_to([2.7, -1.1, 0]), tex(r"n \to 2n + 1", size=38).move_to([5.1, -1.1, 0])), m.VGroup(words("poner un 0", size=28, color=MUTED).move_to([2.7, -1.6, 0]), tex(r"n \to 2n", size=38).move_to([5.1, -1.6, 0])))
        move(1, 0.6)
        count()
        self.play(m.FadeIn(steps[0]))
        self.wait(0.4)
        move(1, 0.6)
        count()
        self.play(m.FadeIn(steps[1]))
        self.wait(0.5)
        counters = m.VGroup(words("sumar, restar y preguntar si hay cero", size=28, color=GREEN).move_to([3.8, -2.35, 0]), words("alcanza: bastan dos contadores", size=28, color=GREEN).move_to([3.8, -2.85, 0]))
        self.play(m.FadeIn(counters))
        self.wait(1.4)
        end = words("Se le puede quitar mucho a la máquina y sigue igual de capaz", size=34).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
