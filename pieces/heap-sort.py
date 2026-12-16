import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, INK

START = [4, 10, 3, 5, 1, 8, 7]
SPOTS = [(-3.5, 1.9), (-5.1, 0.7), (-1.9, 0.7), (-5.9, -0.5), (-4.3, -0.5), (-2.7, -0.5), (-1.1, -0.5)]
SIDE, ROW = 0.78, -2.1


class Room(Piece):
    def construct(self):
        title = words("Ordenar sacando siempre el mayor", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        values, count = list(START), len(START)

        def place(k):
            return [-3.5 + SIDE * (k - 3), ROW, 0]

        nodes = [m.VGroup(m.Circle(radius=0.36, color=BLUE, fill_color="#0B1B30", fill_opacity=1, stroke_width=4), tex(str(value), size=34)).move_to([*SPOTS[k], 0]).set_z_index(3) for k, value in enumerate(values)]
        links = {k: m.Line([*SPOTS[(k - 1) // 2], 0], [*SPOTS[k], 0], color=MUTED, stroke_width=3) for k in range(1, count)}
        cells = [m.Square(side_length=SIDE, color=MUTED, stroke_width=3).move_to(place(k)) for k in range(count)]
        digits = [tex(str(value), size=38).move_to(place(k)).set_z_index(3) for k, value in enumerate(values)]
        self.play(m.FadeIn(title), *[m.FadeIn(part) for part in (*nodes, *links.values(), *cells, *digits)])

        def swap(a, b, pace):
            bend = 2 if abs(a - b) < 4 else 0.9
            self.play(nodes[a].animate.move_to([*SPOTS[b], 0]), nodes[b].animate.move_to([*SPOTS[a], 0]), digits[a].animate(path_arc=bend).move_to(place(b)), digits[b].animate(path_arc=bend).move_to(place(a)), run_time=pace)
            for row in (nodes, digits, values):
                row[a], row[b] = row[b], row[a]

        def sink(spot, size, pace):
            while 2 * spot + 1 < size:
                child = max((k for k in (2 * spot + 1, 2 * spot + 2) if k < size), key=lambda k: values[k])
                if values[child] <= values[spot]:
                    return
                swap(spot, child, pace)
                spot = child

        def note(text, y, color=INK):
            line = words(text, size=28, color=color).move_to([3.8, y, 0])
            self.play(m.FadeIn(line), run_time=0.5)

        note("1. armar un montículo con el mayor arriba", 2.0, BLUE)
        note("de abajo hacia arriba, cada padre baja", 1.5)
        note("si tiene un hijo mayor: $O(n)$", 1.05)
        for spot in (2, 1, 0):
            self.play(nodes[spot][0].animate.set_stroke(AMBER, width=6), run_time=0.25)
            marked = nodes[spot]
            sink(spot, count, 0.6)
            self.play(marked[0].animate.set_stroke(BLUE, width=4), run_time=0.25)
        assert all(values[(k - 1) // 2] > values[k] for k in range(1, count))
        self.wait(0.4)
        note("2. cambiar la raíz con el último", 0.2, GREEN)
        note("el mayor queda en su puesto, al final", -0.3)
        note("y el que subió baja: $O(\\log n)$", -0.75)
        for last in range(count - 1, 0, -1):
            pace = 0.6 if last > 4 else 0.4
            swap(0, last, pace)
            self.play(m.FadeOut(links[last]), nodes[last][0].animate.set_stroke(GREEN), cells[last].animate.set_stroke(GREEN), digits[last].animate.set_color(GREEN), run_time=0.25)
            sink(0, last, pace * 0.85)
        self.play(nodes[0][0].animate.set_stroke(GREEN), cells[0].animate.set_stroke(GREEN), digits[0].animate.set_color(GREEN), run_time=0.3)
        assert values == sorted(START)
        self.wait(0.3)
        cost = m.VGroup(
            words("$n$ veces $\\log n$: $O(n \\log n)$ en el peor caso,", size=28, color=AMBER).move_to([3.8, -1.65, 0]),
            words("y sin pedir otro arreglo", size=28, color=AMBER).move_to([3.8, -2.1, 0]),
        )
        self.play(m.FadeIn(cost))
        self.wait(1.5)
        end = words("El montículo se achica y lo ordenado crece, en el mismo arreglo", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
