import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

VALUES = [8, 3, 5, 9, 4]
SIDE, LEFT, TOP, LOW, GAP = 0.8, -5.9, 1.35, -1.3, 1.15


class Room(Piece):
    def construct(self):
        title = words("Guardar en fila o guardar con flechas", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        names = [words("arreglo", size=28, color=BLUE).move_to([-3.5, TOP + 0.95, 0]), words("lista encadenada", size=28, color=GREEN).move_to([-3.5, LOW + 0.85, 0])]
        cells = [m.Square(side_length=SIDE, color=MUTED, stroke_width=3).move_to([LEFT + SIDE * k, TOP, 0]) for k in range(6)]
        marks = [tex(str(k), size=22, color=MUTED).move_to([LEFT + SIDE * k, TOP - 0.6, 0]) for k in range(6)]
        digits = [tex(str(value), size=40, color=BLUE).move_to([LEFT + SIDE * k, TOP, 0]) for k, value in enumerate(VALUES)]

        def spot(k):
            return -6.35 + GAP * k

        def node(value, k, y=LOW):
            left = m.Rectangle(width=0.5, height=0.6, color=GREEN, stroke_width=3).move_to([spot(k) - 0.1, y, 0])
            right = m.Rectangle(width=0.25, height=0.6, color=GREEN, stroke_width=3).move_to([spot(k) + 0.275, y, 0])
            return m.VGroup(left, right, tex(str(value), size=36).move_to([spot(k) - 0.1, y, 0]), m.Dot([spot(k) + 0.275, y, 0], radius=0.05, color=INK))

        def link(k, j, y=LOW, color=INK):
            return m.Arrow([spot(k) + 0.275, y, 0], [spot(j) - 0.35, LOW, 0], buff=0, color=color, stroke_width=4, tip_length=0.16, max_tip_length_to_length_ratio=0.4)

        nodes = [node(value, k + 1) for k, value in enumerate(VALUES)]
        links = [link(k, k + 1) for k in range(1, 5)]
        first = words("primero", size=24, color=AMBER).move_to([spot(1), LOW - 1.2, 0])
        pointer = m.Arrow([spot(1), LOW - 1.0, 0], [spot(1), LOW - 0.32, 0], buff=0, color=AMBER, stroke_width=5, tip_length=0.18, max_tip_length_to_length_ratio=0.4)
        self.play(m.FadeIn(title), *[m.FadeIn(part) for part in (*names, *cells, *marks, *digits, *nodes, *links, first, pointer)])
        task = words("poner un 7 al comienzo", size=32, color=AMBER).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(task))
        self.wait(0.4)
        for k in range(4, -1, -1):
            self.play(digits[k].animate.shift([SIDE, 0, 0]), run_time=0.38)
        seven = tex("7", size=40, color=AMBER).move_to([LEFT, TOP, 0])
        shift = words("arreglo: se corren los 5, $O(n)$", size=28, color=BLUE).move_to([3.8, 1.45, 0])
        self.play(m.FadeIn(seven), m.FadeIn(shift), run_time=0.6)
        self.wait(0.5)
        fresh = node(7, 0)
        fresh[2].set_color(AMBER)
        self.play(m.FadeIn(fresh), run_time=0.5)
        self.play(m.GrowArrow(link(0, 1)), run_time=0.5)
        self.play(pointer.animate.shift([-GAP, 0, 0]), first.animate.shift([-GAP, 0, 0]), run_time=0.6)
        relink = words("lista: se cambian 2 flechas, $O(1)$", size=28, color=GREEN).move_to([3.8, 0.95, 0])
        self.play(m.FadeIn(relink))
        self.wait(0.8)
        ask = words("leer la posición 4", size=32, color=AMBER).move_to([3.8, -0.05, 0])
        self.play(m.FadeIn(ask), run_time=0.5)
        jump = m.Square(side_length=SIDE, color=AMBER, stroke_width=7).move_to([LEFT + SIDE * 4, TOP, 0]).set_z_index(5)
        direct = words("arreglo: se calcula dónde está, $O(1)$", size=28, color=BLUE).move_to([3.8, -0.7, 0])
        self.play(m.FadeIn(jump), m.FadeIn(direct), run_time=0.6)
        self.wait(0.4)
        walker = m.Rectangle(width=0.86, height=0.74, color=AMBER, stroke_width=7).move_to([spot(0) + 0.02, LOW, 0]).set_z_index(5)
        self.play(m.FadeIn(walker), run_time=0.3)
        for k in range(1, 5):
            self.play(walker.animate.move_to([spot(k) + 0.02, LOW, 0]), run_time=0.4)
            self.wait(0.12)
        walk = words("lista: hay que pasar por todos, $O(n)$", size=28, color=GREEN).move_to([3.8, -1.2, 0])
        self.play(m.FadeIn(walk))
        self.wait(0.9)
        both = m.VGroup(
            words("los nodos pueden estar regados", size=28, color=MUTED).move_to([3.8, -2.1, 0]),
            words("por la memoria: las flechas los unen", size=28, color=MUTED).move_to([3.8, -2.6, 0]),
        )
        self.play(m.FadeIn(both))
        self.wait(1.5)
        end = words("Una estructura es buena según lo que más se le pida", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
