import manimgx as m
from style import Piece, Plane, tex, words, INK, MUTED, DIM, BLUE, DEEP, TEAL, AMBER, ORANGE, PURPLE, RED

U = (3, 1)
V = (1, 2)


class Room(Piece):
    def shape(self, plane, points, color, opacity=0.85):
        return m.Polygon(*[plane.at(*p) for p in points], color=color, fill_color=color, fill_opacity=opacity, stroke_width=1.5)

    def construct(self):
        plane = Plane(center=(-5.6, -2.7), unit=1.45)
        title = words("¿Cuánta área encierran dos vectores?", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        area = self.shape(plane, [(0, 0), U, (4, 3), V], AMBER, 0.45)
        u = plane.arrow(*U, BLUE).set_z_index(3)
        v = plane.arrow(*V, TEAL).set_z_index(3)
        u_name = tex("(3, 1)", size=36, color=BLUE).next_to(plane.at(*U), m.RIGHT, buff=0.35).set_z_index(4)
        v_name = tex("(1, 2)", size=36, color=TEAL).next_to(plane.at(*V), m.LEFT, buff=0.2).set_z_index(4)
        self.play(m.FadeIn(title))
        self.play(m.GrowArrow(u), m.GrowArrow(v), m.FadeIn(u_name), m.FadeIn(v_name))
        self.play(m.FadeIn(area))
        self.wait(1)

        box = m.Rectangle(width=4 * plane.unit, height=3 * plane.unit, color=INK, stroke_width=2.5).move_to(plane.at(2, 1.5))
        row = [tex("4 \\cdot 3 = 12", size=40)]
        row[0].move_to([4.1, 1.9, 0])
        self.play(m.Create(box), m.FadeOut(u_name), m.FadeOut(v_name), m.FadeIn(row[0]))
        self.wait(0.6)

        cuts = [
            ([[(0, 0), (3, 0), (3, 1)], [(4, 3), (1, 3), (1, 2)]], DEEP, "-\\,3"),
            ([[(0, 0), (1, 2), (0, 2)], [(4, 3), (3, 1), (4, 1)]], PURPLE, "-\\,2"),
            ([[(3, 0), (4, 0), (4, 1), (3, 1)], [(0, 2), (1, 2), (1, 3), (0, 3)]], ORANGE, "-\\,2"),
        ]
        notes = ["dos triángulos", "dos triángulos", "dos cuadrados"]
        pieces = m.VGroup()
        texts = m.VGroup(row[0])
        for (pair, color, value), note in zip(cuts, notes):
            shapes = m.VGroup(*[self.shape(plane, points, color) for points in pair])
            line = m.VGroup(tex(value, size=40, color=color), words(note, size=28, color=MUTED)).arrange(m.RIGHT, buff=0.35)
            line.next_to(texts, m.DOWN, buff=0.28, aligned_edge=m.LEFT)
            self.play(m.FadeIn(shapes), m.FadeIn(line), run_time=0.9)
            self.wait(0.5)
            pieces.add(shapes)
            texts.add(line)
        result = tex("= 5", size=46, color=AMBER).next_to(texts, m.DOWN, buff=0.32, aligned_edge=m.LEFT)
        self.play(m.FadeIn(result), m.Indicate(area, color=AMBER, scale_factor=1.03))
        self.wait(1.2)

        formula = tex(r"\det \begin{pmatrix} 3 & 1 \\ 1 & 2 \end{pmatrix} = 3 \cdot 2 - 1 \cdot 1 = 5", size=38, color=AMBER).move_to([3.9, 0.4, 0])
        self.play(m.FadeOut(texts), m.FadeOut(result), m.FadeOut(pieces), m.FadeOut(box), m.FadeIn(formula))
        self.wait(2)

        flat = (1.5, 0.5)
        squashed = self.shape(plane, [(0, 0), U, (4.5, 1.5), flat], RED, 0.45)
        zero = tex(r"\det \begin{pmatrix} 3 & 1.5 \\ 1 & 0.5 \end{pmatrix} = 0", size=38, color=RED).move_to([3.9, -1.2, 0])
        self.play(m.Transform(area, squashed), m.Transform(v, plane.arrow(*flat, TEAL).set_z_index(3)), run_time=2)
        self.play(m.FadeIn(zero))
        end = words("Si los vectores se alinean, el área se aplasta", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
