import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

SIZE, CENTER, REACH = 8, (-3.5, 0.35), 1.55
SIDE, ROW = 0.68, -2.45


class Room(Piece):
    def construct(self):
        title = words("Una fila donde nadie tiene que correrse", size=36, color=MUTED).to_edge(m.UP, buff=0.5)

        def ring(k, reach=REACH):
            angle = math.pi / 2 - 2 * math.pi * k / SIZE
            return [CENTER[0] + reach * math.cos(angle), CENTER[1] + reach * math.sin(angle), 0]

        def flat(k):
            return [-3.5 + SIDE * (k - (SIZE - 1) / 2), ROW, 0]

        spots = [m.Circle(radius=0.4, color=MUTED, stroke_width=3).move_to(ring(k)) for k in range(SIZE)]
        cells = [m.Square(side_length=SIDE, color=MUTED, stroke_width=3).move_to(flat(k)) for k in range(SIZE)]
        marks = [tex(str(k), size=22, color=MUTED).move_to(ring(k, REACH + 0.6)) for k in range(SIZE)]
        marks += [tex(str(k), size=22, color=MUTED).move_to([flat(k)[0], ROW - 0.52, 0]) for k in range(SIZE)]
        rule = words("se entra por el final y se sale por el frente", size=28).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(rule), *[m.FadeIn(part) for part in (*spots, *cells, *marks)])

        front, count, held = 0, 0, {}

        def needle(k, color, reach):
            return m.Arrow([*CENTER, 0], ring(k, reach), buff=0, color=color, stroke_width=6, tip_length=0.2, max_tip_length_to_length_ratio=0.35)

        pointer = needle(0, AMBER, REACH - 0.48)
        self.play(m.FadeIn(pointer), run_time=0.4)

        def enter(letter, pace):
            nonlocal count
            spot = (front + count) % SIZE
            count += 1
            held[spot] = [tex(rf"\mathrm{{{letter}}}", size=36, color=GREEN).move_to(place) for place in (ring(spot), flat(spot))]
            self.play(*[m.FadeIn(one, shift=[0, -0.3, 0]) for one in held[spot]], spots[spot].animate.set_stroke(GREEN), cells[spot].animate.set_stroke(GREEN), run_time=pace)

        def leave(pace):
            nonlocal front, count, pointer
            gone = held.pop(front)
            old = front
            front, count = (front + 1) % SIZE, count - 1
            fresh = needle(front, AMBER, REACH - 0.48)
            self.play(*[m.FadeOut(one, shift=[0, 0.35, 0]) for one in gone], spots[old].animate.set_stroke(MUTED), cells[old].animate.set_stroke(MUTED), m.FadeOut(pointer), m.FadeIn(fresh), run_time=pace)
            pointer = fresh

        for letter in "ABCDEF":
            enter(letter, 0.4)
        slow = m.VGroup(
            words("al salir A, en una lista común", size=28, color=RED).move_to([3.8, 1.35, 0]),
            words("se corren todos los demás: $O(n)$", size=28, color=RED).move_to([3.8, 0.9, 0]),
        )
        self.play(m.FadeIn(slow))
        self.wait(0.9)
        fast = m.VGroup(
            words("aquí solo se mueve el frente:", size=28, color=AMBER).move_to([3.8, 0.2, 0]),
            tex(r"f \to (f + 1) \bmod 8", size=42, color=AMBER).move_to([3.8, -0.35, 0]),
        )
        self.play(m.FadeIn(fast))
        for _ in range(3):
            leave(0.65)
            self.wait(0.15)
        place = words("y el que llega va a la casilla", size=28, color=GREEN).move_to([3.8, -1.1, 0])
        self.play(m.FadeIn(place))
        shown = None
        for letter in "GHIJ":
            spot = (front + count) % SIZE
            fresh = tex(rf"(f + n) \bmod 8 = ({front} + {count}) \bmod 8 = {spot}", size=38, color=GREEN).move_to([3.8, -1.65, 0])
            if shown:
                self.remove(shown)
            self.add(fresh)
            shown = fresh
            enter(letter, 0.6)
            self.wait(0.4)
        cost = words("entrar y salir cuestan $O(1)$", size=28).move_to([3.8, -2.45, 0])
        self.play(m.FadeIn(cost))
        self.wait(1.5)
        end = words("El arreglo da la vuelta, y la fila camina sobre él", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
