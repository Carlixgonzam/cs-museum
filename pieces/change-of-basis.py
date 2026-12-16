import manimgx as m
from style import Piece, Plane, tex, words, MUTED, DIM, BLUE, TEAL, AMBER

BASIS = ((1, -1), (1, 1))


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-3.4, -0.5), unit=0.8)
        title = words("¿Dónde está este vector?", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        straight = plane.grid(3, color=DIM)
        v = plane.arrow(1, 3, AMBER, width=8).set_z_index(5)
        v_name = tex("v", size=44, color=AMBER).next_to(plane.at(1, 3), m.RIGHT, buff=0.2).set_z_index(5)
        self.play(m.FadeIn(title), m.Create(straight))
        self.play(m.GrowArrow(v), m.FadeIn(v_name))

        e1 = plane.arrow(1, 0, BLUE).set_z_index(3)
        ups = m.VGroup(*[plane.arrow(1, k + 1, TEAL, start=(1, k)) for k in range(3)]).set_z_index(3)
        usual = words("con la base canónica", size=30, color=MUTED).move_to([3.7, 2.1, 0])
        usual_value = tex(r"v = 1\,e_1 + 3\,e_2", size=42).next_to(usual, m.DOWN, buff=0.25)
        self.play(m.GrowArrow(e1), m.FadeIn(usual))
        self.play(m.LaggedStart(*[m.GrowArrow(a) for a in ups], lag_ratio=0.4), run_time=1.5)
        self.play(m.FadeIn(usual_value))
        self.wait(1.5)

        tilted = plane.grid(2, matrix=BASIS, color=DIM)
        self.play(m.FadeOut(e1), m.FadeOut(ups))
        self.play(m.FadeOut(straight[:2]), m.FadeOut(straight[12:]),
                  *[m.Transform(line, turned) for line, turned in zip(straight[2:12], tilted)], run_time=2.2)
        b1s = m.VGroup(*[plane.arrow(k + 1, k + 1, BLUE, start=(k, k)) for k in range(2)]).set_z_index(3)
        b2 = plane.arrow(1, 3, TEAL, start=(2, 2)).set_z_index(3)
        other = words("con $b_1 = (1, 1)$ y $b_2 = (-1, 1)$", size=30, color=MUTED).move_to([3.7, 0.3, 0])
        other_value = tex(r"v = 2\,b_1 + 1\,b_2", size=42).next_to(other, m.DOWN, buff=0.25)
        self.play(m.FadeIn(other))
        self.play(m.LaggedStart(*[m.GrowArrow(a) for a in b1s], lag_ratio=0.5), run_time=1.3)
        self.play(m.GrowArrow(b2))
        self.play(m.FadeIn(other_value))
        self.wait(1.6)
        translate = tex(r"\begin{pmatrix} 1 & -1 \\ 1 & 1 \end{pmatrix} \begin{pmatrix} 2 \\ 1 \end{pmatrix} = \begin{pmatrix} 1 \\ 3 \end{pmatrix}", size=42, color=AMBER).move_to([3.7, -1.7, 0])
        self.play(m.FadeIn(translate))
        self.wait(1.2)
        end = words("El vector no se movió: cambiaron sus coordenadas", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
