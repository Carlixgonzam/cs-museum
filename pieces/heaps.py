import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, INK

START = [4, 5, 6, 15, 9, 7, 20, 16, 25]
SPOTS = [(-3.5, 2.0), (-5.2, 0.95), (-1.8, 0.95), (-6.05, -0.1), (-4.35, -0.1), (-2.65, -0.1), (-0.95, -0.1), (-6.5, -1.15), (-5.6, -1.15), (-4.75, -1.15)]
SIDE, LEFT, ROW = 0.6, -6.2, -2.5


class Room(Piece):
    def construct(self):
        title = words("Un árbol guardado en un arreglo", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        values = list(START)

        def place(k):
            return [LEFT + SIDE * k, ROW, 0]

        def link(k):
            return m.Line([*SPOTS[(k - 1) // 2], 0], [*SPOTS[k], 0], color=MUTED, stroke_width=3)

        def node(value, k):
            return m.VGroup(m.Circle(radius=0.33, color=BLUE, fill_color="#0B1B30", fill_opacity=1, stroke_width=3.5), tex(str(value), size=32)).move_to([*SPOTS[k], 0]).set_z_index(3)

        cells = [m.Square(side_length=SIDE, color=MUTED, stroke_width=2.5).move_to(place(k)) for k in range(10)]
        marks = [tex(str(k), size=22, color=MUTED).move_to([LEFT + SIDE * k, ROW - 0.5, 0]) for k in range(10)]
        links = {k: link(k) for k in range(1, len(values))}
        nodes = [node(value, k) for k, value in enumerate(values)]
        digits = [tex(str(value), size=32).move_to(place(k)).set_z_index(3) for k, value in enumerate(values)]
        law = words("cada padre es menor que sus hijos", size=30).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(law), *[m.FadeIn(part) for part in (*links.values(), *nodes)])
        kids = m.VGroup(words("los hijos de la casilla $j$ están en", size=28, color=MUTED).move_to([3.8, 1.45, 0]), tex(r"2j+1 \quad 2j+2", size=44, color=AMBER).move_to([3.8, 0.9, 0]))
        self.play(*[m.FadeIn(part) for part in (*cells, *marks)], *[m.TransformFromCopy(nodes[k][1], digits[k]) for k in range(len(values))], run_time=1.2)
        self.play(m.FadeIn(kids))
        family = [1, 3, 4]
        self.play(*[nodes[k][0].animate.set_stroke(AMBER) for k in family], *[cells[k].animate.set_color(AMBER) for k in family], run_time=0.5)
        self.wait(0.9)
        self.play(*[nodes[k][0].animate.set_stroke(BLUE) for k in family], *[cells[k].animate.set_color(MUTED) for k in family], run_time=0.4)

        def swap(a, b, pace=0.9):
            self.play(nodes[a].animate.move_to([*SPOTS[b], 0]), nodes[b].animate.move_to([*SPOTS[a], 0]), digits[a].animate(path_arc=2).move_to(place(b)), digits[b].animate(path_arc=2).move_to(place(a)), run_time=pace)
            for row in (nodes, digits, values):
                row[a], row[b] = row[b], row[a]

        def note(text, y, color=INK):
            line = words(text, size=28, color=color).move_to([3.8, y, 0])
            self.play(m.FadeIn(line), run_time=0.5)

        note("entra el 2, en la primera casilla libre", 0.1, GREEN)
        spot = len(values)
        values.append(2)
        links[spot] = link(spot)
        nodes.append(node(2, spot))
        nodes[spot][0].set_stroke(GREEN)
        digits.append(tex("2", size=32, color=GREEN).move_to(place(spot)).set_z_index(3))
        self.play(m.FadeIn(links[spot]), m.FadeIn(nodes[spot]), m.FadeIn(digits[spot]), run_time=0.5)
        note("y sube mientras sea menor que su padre", -0.4)
        ups = 0
        while spot and values[spot] < values[(spot - 1) // 2]:
            swap(spot, (spot - 1) // 2)
            spot, ups = (spot - 1) // 2, ups + 1
        self.wait(0.5)
        note("sale el menor, que siempre está arriba", -1.15, ORANGE)
        self.play(m.FadeOut(nodes[0], shift=[0, 0.4, 0]), m.FadeOut(digits[0], shift=[0, 0.4, 0]), run_time=0.5)
        last = len(values) - 1
        self.play(nodes[last].animate.move_to([*SPOTS[0], 0]), digits[last].animate(path_arc=1).move_to(place(0)), m.FadeOut(links[last]), run_time=0.8)
        nodes[0], digits[0], values[0] = nodes.pop(), digits.pop(), values.pop()
        self.play(nodes[0][0].animate.set_stroke(ORANGE), run_time=0.3)
        note("el último toma su puesto y baja", -1.65)
        spot = 0
        while 2 * spot + 1 < len(values):
            child = min((k for k in (2 * spot + 1, 2 * spot + 2) if k < len(values)), key=lambda k: values[k])
            if values[child] >= values[spot]:
                break
            swap(spot, child)
            spot = child
        self.wait(0.4)
        cost = words("se recorre solo una rama: $O(\\log n)$", size=28, color=AMBER).move_to([3.8, -2.5, 0])
        self.play(m.FadeIn(cost))
        self.wait(1.4)
        end = words("No está ordenado, pero el menor siempre está a la mano", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
