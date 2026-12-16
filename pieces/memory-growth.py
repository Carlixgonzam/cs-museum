import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, INK

VALUES = [4, 9, 2, 7, 5, 8]
SIDE, LEFT = 0.78, -5.4
FIRST, SECOND, THIRD, SPARE = 1.5, 0.35, -1.35, -2.5


class Room(Piece):
    def construct(self):
        title = words("Dar la vuelta a una lista, de dos maneras", size=36, color=MUTED).to_edge(m.UP, buff=0.5)

        def place(k, y):
            return [LEFT + SIDE * k, y, 0]

        def box(spot, color):
            return m.Square(side_length=SIDE, color=color, stroke_width=3).move_to(spot)

        def digit(value, spot, color=INK):
            return tex(str(value), size=38, color=color).move_to(spot).set_z_index(3)

        size = len(VALUES)
        given = [m.VGroup(box(place(k, FIRST), MUTED), digit(value, place(k, FIRST))) for k, value in enumerate(VALUES)]
        one = words("1. escribirla al revés en una lista nueva", size=28, color=ORANGE).move_to([3.8, 2.0, 0])
        self.play(m.FadeIn(title), m.FadeIn(one), *[m.FadeIn(cell) for cell in given])
        self.wait(0.4)
        meter = None
        for k in range(size):
            spot = place(k, SECOND)
            fresh = words(f"espacio extra: {k + 1}", size=28, color=ORANGE).move_to([3.8, 1.5, 0])
            if meter:
                self.remove(meter)
            self.add(fresh)
            meter = fresh
            mover = digit(VALUES[-1 - k], place(size - 1 - k, FIRST))
            self.play(m.FadeIn(box(spot, ORANGE), run_time=0.2), mover.animate.move_to(spot), run_time=0.5)
        grow = words("crece con la lista: $O(n)$", size=28, color=ORANGE).move_to([3.8, 1.0, 0])
        self.play(m.FadeIn(grow))
        self.wait(0.7)
        two = words("2. intercambiar los extremos", size=28, color=GREEN).move_to([3.8, 0.1, 0])
        frames = [box(place(k, THIRD), MUTED) for k in range(size)]
        cells = [digit(value, place(k, THIRD)) for k, value in enumerate(VALUES)]
        hole = place(2.5, SPARE)
        spare = box(hole, GREEN)
        self.play(m.FadeIn(two), *[m.FadeIn(part) for part in (*frames, *cells)])
        once = words("espacio extra: 1, siempre la misma casilla", size=28, color=GREEN).move_to([3.8, -0.4, 0])
        self.play(m.FadeIn(spare), m.FadeIn(once))
        for a in range(size // 2):
            b = size - 1 - a
            self.play(cells[a].animate.move_to(hole), frames[a].animate.set_stroke(AMBER), frames[b].animate.set_stroke(AMBER), run_time=0.45)
            self.play(cells[b].animate(path_arc=0.9).move_to(place(a, THIRD)), run_time=0.45)
            self.play(cells[a].animate.move_to(place(b, THIRD)), run_time=0.45)
            cells[a], cells[b] = cells[b], cells[a]
            self.play(frames[a].animate.set_stroke(GREEN), frames[b].animate.set_stroke(GREEN), run_time=0.2)
        fixed = words("no crece: $O(1)$", size=28, color=GREEN).move_to([3.8, -0.9, 0])
        self.play(m.FadeIn(fixed))
        self.wait(0.7)
        notes = m.VGroup(
            words("las dos tardan $O(n)$;", size=28).move_to([3.8, -1.75, 0]),
            words("la segunda borra la lista original", size=28, color=MUTED).move_to([3.8, -2.2, 0]),
        )
        for note in notes:
            self.play(m.FadeIn(note), run_time=0.5)
            self.wait(0.4)
        self.wait(1.2)
        end = words("El mismo tiempo no quiere decir la misma memoria", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
