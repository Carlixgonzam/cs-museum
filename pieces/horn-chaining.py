import math
import manimgx as m
from style import Piece, flight, bow, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

PLACES = {"Q": (-3.4, 2.25), "P": (-3.4, 1.05), "M": (-1.7, -0.1), "L": (-4.3, -0.95), "A": (-5.9, -2.45), "B": (-1.7, -2.45)}
RULES = [(("P",), "Q", None), (("L", "M"), "P", (-3.25, 0.2)), (("B", "L"), "M", (-2.15, -1.15)), (("A", "P"), "L", (-5.6, -0.35)), (("A", "B"), "L", (-3.95, -2.0))]
BALL = 0.36


class Room(Piece):
    def construct(self):
        title = words("Reglas que se encienden solas", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        balls = {name: m.VGroup(m.Circle(radius=BALL, color=INK, fill_color="#000000", fill_opacity=1, stroke_width=4).move_to([x, y, 0]), tex(name, size=40).move_to([x, y, 0])).set_z_index(3) for name, (x, y) in PLACES.items()}

        def wires(k, color, width=3):
            needs, gives, gate = RULES[k]
            if gate is None:
                return m.VGroup(flight(bow(PLACES[needs[0]], PLACES[gives], 0, BALL, BALL + 0.05), color, width))
            group = m.VGroup(flight(bow(gate, PLACES[gives], 0, 0, BALL + 0.05), color, width))
            for need in needs:
                x, y = PLACES[need]
                far = math.dist((x, y), gate)
                group.add(m.Line([x + BALL * (gate[0] - x) / far, y + BALL * (gate[1] - y) / far, 0], [*gate, 0], color=color, stroke_width=width))
            return group.add(m.Dot([*gate, 0], radius=0.09, color=color))

        base = [wires(k, MUTED) for k in range(len(RULES))]
        self.play(m.FadeIn(title), *[m.FadeIn(ball) for ball in balls.values()], *[m.FadeIn(wire) for wire in base])
        heads = m.VGroup(words("reglas", size=28, color=MUTED).move_to([2.7, 2.15, 0]), words("premisas que faltan", size=28, color=MUTED).move_to([5.2, 2.15, 0]))
        rows, left, counts = [], [], []

        def count(k, color):
            return tex(str(left[k]), size=38, color=color).move_to([5.2, 1.62 - 0.48 * k, 0])

        for k, (needs, gives, _) in enumerate(RULES):
            left.append(len(needs))
            rows.append(tex(r" \land ".join(needs) + r" \Rightarrow " + gives, size=36).move_to([2.7, 1.62 - 0.48 * k, 0]))
            counts.append(count(k, INK))
        self.play(m.FadeIn(heads), m.LaggedStart(*[m.FadeIn(m.VGroup(row, tick)) for row, tick in zip(rows, counts)], lag_ratio=0.15), run_time=1.2)
        self.wait(0.7)
        start = words("hacia adelante: se sabe A y se sabe B", size=28, color=GREEN).move_to([3.8, -0.95, 0])

        def light(name):
            return m.Circle(radius=BALL, color=GREEN, fill_color=GREEN, fill_opacity=0.55, stroke_width=5).move_to([*PLACES[name], 0]).set_z_index(4)

        self.play(m.FadeIn(start), m.FadeIn(light("A")), m.FadeIn(light("B")))
        self.wait(0.6)
        known, waiting, on = {"A", "B"}, ["A", "B"], []
        while waiting:
            name = waiting.pop(0)
            for k, (needs, gives, _) in enumerate(RULES):
                if name not in needs:
                    continue
                left[k] -= 1
                fresh = count(k, GREEN if left[k] == 0 else AMBER)
                self.play(m.FadeOut(counts[k]), m.FadeIn(fresh), run_time=0.35)
                counts[k] = fresh
                if left[k] == 0 and gives not in known:
                    known.add(gives)
                    waiting.append(gives)
                    wire = wires(k, GREEN, 5).set_z_index(1)
                    on.append(wire)
                    self.play(m.FadeIn(wire), m.FadeIn(light(gives)), rows[k].animate.set_color(GREEN), run_time=0.6)
                    self.wait(0.25)
        done = words("cada premisa se descuenta una sola vez", size=28).move_to([3.8, -1.45, 0])
        self.play(m.FadeIn(done))
        self.wait(0.9)
        back = words("hacia atrás: se pregunta por Q", size=28, color=AMBER).move_to([3.8, -2.1, 0])
        self.play(m.FadeIn(back), run_time=0.6)
        for group in (("Q",), ("P",), ("L", "M"), ("A", "B")):
            rings = m.VGroup(*[m.Circle(radius=BALL + 0.12, color=AMBER, stroke_width=6).move_to([*PLACES[name], 0]).set_z_index(5) for name in group])
            self.play(m.FadeIn(rings), run_time=0.45)
            self.wait(0.2)
        stop = words("y se baja hasta llegar a lo que ya se sabe", size=28, color=AMBER).move_to([3.8, -2.6, 0])
        self.play(m.FadeIn(stop))
        self.wait(1.4)
        end = words("De los hechos a la pregunta, o de la pregunta a los hechos", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
