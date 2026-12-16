import math
import manimgx as m
from style import Piece, Plane, tex, words, MUTED, DIM, BLUE, TEAL, AMBER, RED, GREEN

HALF = math.sqrt(0.5)


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-3.5, -0.4), unit=0.95)
        title = words("Una matriz simétrica, en tres pasos sencillos", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(
            m.Line(plane.at(-3.2, 0), plane.at(3.2, 0), color=DIM, stroke_width=2),
            m.Line(plane.at(0, -2.9), plane.at(0, 2.9), color=DIM, stroke_width=2),
        )

        def picture(turn, stretch):
            c, s = math.cos(turn), math.sin(turn)

            def place(x, y):
                return plane.at(c * stretch * x - s * y, s * stretch * x + c * y)

            ring = m.ParametricFunction(lambda t: place(math.cos(t), math.sin(t)), t_range=[0, 2 * math.pi, 0.03], color=AMBER, stroke_width=4)
            one = plane.arrow(c * stretch, s * stretch, BLUE).set_z_index(3)
            two = plane.arrow(-s, c, TEAL).set_z_index(3)
            return m.VGroup(ring, one, two)

        turn, stretch = m.ValueTracker(math.pi / 4), m.ValueTracker(1)
        shape = m.always_redraw(lambda: picture(turn.get_value(), stretch.get_value()))
        name = tex(r"A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}", size=44).move_to([2.6, 2.0, 0])
        pieces = tex("A", "=", "Q", "D", "Q^t", size=50).move_to([5.4, 2.0, 0])
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(name))
        self.play(m.FadeIn(shape))
        own = words("dos vectores propios perpendiculares", size=30, color=MUTED).move_to([3.9, 1.0, 0])
        self.play(m.FadeIn(own), m.FadeIn(pieces))
        self.wait(1)
        steps = [
            ("$Q^t$: girar hasta los ejes", 4, lambda: turn.animate.set_value(0)),
            ("$D$: estirar por 3 y por 1", 3, lambda: stretch.animate.set_value(3)),
            ("$Q$: girar de vuelta", 2, lambda: turn.animate.set_value(math.pi / 4)),
        ]
        notes = m.VGroup()
        for k, (text, part, move) in enumerate(steps):
            note = words(text, size=34, color=AMBER).move_to([3.9, 0.2 - 0.6 * k, 0])
            self.play(m.FadeIn(note), pieces[part].animate.set_color(AMBER), run_time=0.6)
            self.play(move(), run_time=1.8)
            self.play(note.animate.set_color(MUTED), run_time=0.4)
            notes.add(note)
        result = words("girar, estirar, girar: eso era $A$", size=32, color=GREEN).move_to([3.9, -1.8, 0])
        self.play(m.FadeIn(result))
        self.wait(1.6)

        other = words("Sin simetría no siempre pasa", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(shape), m.FadeOut(m.VGroup(name, pieces, own, notes, result)), m.FadeOut(title), m.FadeIn(other))
        crooked = tex(r"B = \begin{pmatrix} 2 & 1 \\ 0 & 1 \end{pmatrix}", size=44).move_to([3.9, 1.8, 0])
        one = plane.arrow(1.6, 0, BLUE, width=7)
        two = plane.arrow(-1.2, 1.2, RED, width=7)
        rails = m.VGroup(
            m.DashedLine(plane.at(-3, 0), plane.at(3, 0), color=BLUE, stroke_width=2),
            m.DashedLine(plane.at(2.4, -2.4), plane.at(-2.4, 2.4), color=RED, stroke_width=2),
        )
        tilt = words("sus vectores propios no son perpendiculares", size=30, color=RED).move_to([3.9, 0.7, 0])
        self.play(m.FadeIn(crooked), m.Create(rails))
        self.play(m.GrowArrow(one), m.GrowArrow(two), m.FadeIn(tilt))
        self.wait(1.6)
        end = words("Simétrica: siempre hay una base ortonormal de vectores propios", size=34).to_edge(m.UP, buff=0.5)
        law = tex(r"A = A^t \;\Longrightarrow\; A = Q D Q^t", size=46, color=GREEN).move_to([3.9, -0.8, 0])
        self.play(m.FadeOut(other), m.FadeIn(end), m.FadeIn(law))
        self.wait(3)
