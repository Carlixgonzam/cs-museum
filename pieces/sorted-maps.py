import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, INK

KEYS = [3, 7, 8, 12, 15, 19, 23, 26, 31, 34, 38, 42, 47, 51, 56]
SIDE, LEFT, TOP, DROP = 0.41, -6.4, 1.75, 0.78
TARGET, LOW, HIGH = 38, 20, 45


class Room(Piece):
    def construct(self):
        title = words("Llaves en orden: descartar de a mitades", size=36, color=MUTED).to_edge(m.UP, buff=0.5)

        def place(k, y):
            return [LEFT + SIDE * k, y, 0]

        def row(y, low, high):
            group = m.VGroup()
            for k, key in enumerate(KEYS):
                alive = low <= k <= high
                group.add(m.VGroup(m.Square(side_length=SIDE, color=MUTED if alive else DIM, fill_color=BLUE, fill_opacity=0.35 if alive else 0, stroke_width=2), tex(str(key), size=24, color=INK if alive else DIM)).move_to(place(k, y)))
            return group

        ask = words(f"buscar el {TARGET}", size=32, color=AMBER).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(ask))
        low, high, steps = 0, len(KEYS) - 1, 0
        while True:
            y = TOP - DROP * steps
            self.play(m.FadeIn(row(y, low, high)), run_time=0.5)
            middle = (low + high) // 2
            steps += 1
            found = KEYS[middle] == TARGET
            color = GREEN if found else AMBER
            ring = m.Square(side_length=SIDE + 0.06, color=color, stroke_width=6).move_to(place(middle, y)).set_z_index(4)
            if found:
                text = f"{TARGET}: aquí está, con {steps} comparaciones"
            elif KEYS[middle] < TARGET:
                text = f"{KEYS[middle]} es menor: sobra la mitad izquierda"
            else:
                text = f"{KEYS[middle]} es mayor: sobra la mitad derecha"
            self.play(m.FadeIn(ring), m.FadeIn(words(text, size=28, color=color if found else INK).move_to([3.8, 1.5 - 0.48 * (steps - 1), 0])), run_time=0.5)
            self.wait(0.5)
            if found:
                break
            if KEYS[middle] < TARGET:
                low = middle + 1
            else:
                high = middle - 1
        assert steps == 4
        size = words("15 llaves, a lo sumo 4; un millón, a lo sumo 20", size=28, color=AMBER).move_to([3.8, -0.6, 0])
        self.play(m.FadeIn(size))
        self.wait(1)
        between = words(f"¿cuáles están entre {LOW} y {HIGH}?", size=30, color=GREEN).move_to([3.8, -1.35, 0])
        y = -1.85
        band = row(y, 0, -1)
        self.play(m.FadeIn(between), m.FadeIn(band), run_time=0.5)
        hits = [k for k, key in enumerate(KEYS) if LOW <= key <= HIGH]
        start = m.Arrow([place(hits[0], y)[0], y - 0.85, 0], [place(hits[0], y)[0], y - 0.25, 0], buff=0, color=GREEN, stroke_width=5, tip_length=0.16, max_tip_length_to_length_ratio=0.4)
        self.play(m.FadeIn(start), run_time=0.3)
        for k in hits:
            cell = m.VGroup(m.Square(side_length=SIDE, color=GREEN, fill_color=GREEN, fill_opacity=0.35, stroke_width=3), tex(str(KEYS[k]), size=24)).move_to(place(k, y)).set_z_index(3)
            self.play(m.FadeIn(cell), start.animate.move_to([place(k, y)[0], y - 0.55, 0]), run_time=0.3)
        walk = m.VGroup(
            words("se busca la primera y se sigue en orden", size=28).move_to([3.8, -1.9, 0]),
            words("una tabla de hash tendría que mirarlas todas", size=28, color=ORANGE).move_to([3.8, -2.45, 0]),
        )
        for part in walk:
            self.play(m.FadeIn(part), run_time=0.5)
            self.wait(0.4)
        self.wait(1.2)
        end = words("El orden cuesta al guardar, y se cobra al preguntar", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
