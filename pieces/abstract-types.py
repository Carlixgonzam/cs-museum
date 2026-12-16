import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, INK

STEPS = [("poner", 5), ("poner", 8), ("poner", 3), ("sacar", None), ("poner", 6), ("sacar", None), ("sacar", None)]
SIDE, UPPER, LOWER = 0.7, -0.55, -2.15


class Room(Piece):
    def construct(self):
        title = words("Una promesa, y dos maneras de cumplirla", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        wall = m.DashedLine([-6.8, 0.55, 0], [-0.3, 0.55, 0], color=MUTED, stroke_width=3)
        above = words("lo que ve el programa", size=24, color=MUTED).move_to([-3.55, 2.25, 0])
        promise = m.VGroup(
            words("pila: poner($x$) y sacar()", size=30, color=AMBER).move_to([3.8, 2.0, 0]),
            words("promete que sale el último que entró", size=28).move_to([3.8, 1.5, 0]),
        )
        self.play(m.FadeIn(title), m.FadeIn(promise), m.FadeIn(wall), m.FadeIn(above))
        names = [words("arreglo", size=26, color=BLUE).move_to([-6.1, UPPER, 0]), words("nodos", size=26, color=ORANGE).move_to([-6.1, LOWER, 0])]
        slots = [m.Square(side_length=SIDE, color=DIM, stroke_width=3).move_to([-4.6 + SIDE * k, UPPER, 0]) for k in range(5)]
        root = m.Dot([-5.0, LOWER, 0], radius=0.07, color=ORANGE)
        self.play(*[m.FadeIn(part) for part in (*names, *slots, root)])
        hidden = words("debajo de la línea, nadie mira", size=28, color=MUTED).move_to([3.8, 0.75, 0])
        self.play(m.FadeIn(hidden), run_time=0.5)

        def spot(k):
            return [-4.1 + 1.25 * k, LOWER, 0]

        def arrow(start, stop):
            return m.Arrow([start, LOWER, 0], [stop, LOWER, 0], buff=0.02, color=ORANGE, stroke_width=4, tip_length=0.15, max_tip_length_to_length_ratio=0.4)

        def node(value, last):
            x = spot(0)[0]
            group = m.VGroup(m.Circle(radius=0.34, color=ORANGE, fill_color=ORANGE, fill_opacity=0.25, stroke_width=4).move_to(spot(0)), tex(str(value), size=36).move_to(spot(0)))
            if not last:
                group.add(arrow(x + 0.36, x + 0.89))
            return group

        entry = arrow(-4.93, spot(0)[0] - 0.36)

        pile, shown, answers = [], None, []
        for turn, (verb, value) in enumerate(STEPS):
            order = words(f"poner({value})" if verb == "poner" else "sacar()", size=40, color=AMBER).move_to([-3.55, 1.65, 0])
            moves = [m.FadeIn(order)]
            if shown:
                moves.append(m.FadeOut(shown))
            self.play(*moves, run_time=0.35)
            shown = order
            if verb == "poner":
                k = len(pile)
                flat = m.VGroup(m.Square(side_length=SIDE, color=BLUE, fill_color=BLUE, fill_opacity=0.3, stroke_width=3), tex(str(value), size=36)).move_to([-4.6 + SIDE * k, UPPER, 0])
                ball = node(value, not pile)
                moves = [m.FadeIn(flat, shift=[0, -0.3, 0]), *[part[1].animate.shift([1.25, 0, 0]) for part in pile]]
                self.play(*moves, run_time=0.4)
                self.play(m.FadeIn(ball), *([] if pile else [m.FadeIn(entry)]), run_time=0.35)
                pile.append((flat, ball, value))
            else:
                flat, ball, value = pile.pop()
                answers.append(value)
                self.play(flat.animate.shift([0, 0.35, 0]), ball.animate.shift([0, 0.35, 0]), run_time=0.3)
                reply = tex(str(value), size=40, color=GREEN).move_to([-4.2 + 0.65 * (len(answers) - 1), 0.95, 0])
                self.play(m.FadeOut(flat), m.FadeOut(ball), m.FadeIn(reply), run_time=0.35)
                if pile:
                    self.play(*[part[1].animate.shift([-1.25, 0, 0]) for part in pile], run_time=0.35)
        assert answers == [3, 6, 8] and [part[2] for part in pile] == [5]
        same = words("las dos responden 3, 6, 8", size=28, color=GREEN).move_to([3.8, 0.0, 0])
        self.play(m.FadeIn(same), m.FadeOut(shown))
        self.wait(0.6)
        notes = m.VGroup(
            words("el tipo abstracto es la promesa;", size=28, color=AMBER).move_to([3.8, -0.85, 0]),
            words("la estructura es cómo se cumple", size=28).move_to([3.8, -1.3, 0]),
            words("se puede cambiar una por otra", size=28).move_to([3.8, -2.05, 0]),
            words("sin tocar el programa que la usa", size=28).move_to([3.8, -2.5, 0]),
        )
        self.play(m.FadeIn(notes[0]), m.FadeIn(notes[1]))
        self.wait(0.8)
        self.play(m.FadeIn(notes[2]), m.FadeIn(notes[3]))
        self.wait(1.4)
        end = words("Primero se decide qué hace, después cómo", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
