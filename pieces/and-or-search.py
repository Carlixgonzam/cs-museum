import manimgx as m
from style import Piece, bow, flight, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

STATES = {1: ("A", True, True), 2: ("B", True, True), 5: ("A", False, True), 6: ("B", False, True), 7: ("A", False, False), 8: ("B", False, False)}
SPOTS = {1: (-3.5, 1.85), 7: (-5.6, 0.1), 5: (-3.2, 0.1), 2: (-0.95, 0.1), 6: (-3.2, -1.3), 8: (-3.2, -2.7)}
FORK = (-4.35, 1.02)


class Room(Piece):
    def construct(self):
        title = words("La aspiradora impredecible", size=36, color=MUTED).to_edge(m.UP, buff=0.5)

        def scene(number, dim=False):
            x, y = SPOTS[number]
            side, *dirty = STATES[number]
            shade = DIM if dim else GREEN if number in (7, 8) else INK
            parts = [m.Square(side_length=0.78, color=shade, fill_color="#000000", fill_opacity=1, stroke_width=3).move_to([x + dx, y, 0]) for dx in (-0.39, 0.39)]
            for dx, soil in zip((-0.39, 0.39), dirty):
                if soil:
                    parts += [m.Dot([x + dx + shift, y - 0.26, 0], radius=0.055, color=DIM if dim else ORANGE) for shift in (-0.2, 0, 0.2)]
            parts.append(m.Circle(radius=0.16, color=DIM if dim else BLUE, fill_color=DIM if dim else BLUE, fill_opacity=0.8, stroke_width=0).move_to([x + (-0.39 if side == "A" else 0.39), y + 0.06, 0]))
            parts.append(tex(str(number), size=28, color=shade if dim else MUTED).move_to([x + 0.98, y + 0.22, 0]))
            return m.VGroup(*parts).set_z_index(2)

        def arrow(a, b, color=MUTED):
            return flight(bow(a, b, 0, 0, 0), color, 4, 0.17)

        self.play(m.FadeIn(title), m.FadeIn(scene(1)))
        strange = m.VGroup(words("al aspirar donde hay mugre, limpia ese cuarto", size=28).move_to([3.8, 2.1, 0]), words("y a veces también el de al lado", size=28).move_to([3.8, 1.65, 0]))
        self.play(m.FadeIn(strange))
        self.wait(0.8)
        trunk = m.Line([-3.8, 1.46, 0], [*FORK, 0], color=MUTED, stroke_width=4)
        other = arrow((-3.0, 1.46), (-1.35, 0.55), DIM)
        names = {"suck": words("Aspirar", size=26, color=BLUE).move_to([-4.85, 1.4, 0]), "right": words("Derecha", size=26, color=MUTED).move_to([-1.35, 1.2, 0])}
        self.play(m.FadeIn(trunk), m.FadeIn(names["suck"]), m.FadeIn(other), m.FadeIn(names["right"]), m.FadeIn(scene(2, True)))
        choose = words("O: el agente escoge, y basta una acción", size=28, color=BLUE).move_to([3.8, 0.85, 0])
        self.play(m.FadeIn(choose))
        self.wait(0.7)
        luck = [arrow(FORK, (-5.3, 0.55)), arrow(FORK, (-3.5, 0.55))]
        arc = m.VMobject(color=ORANGE, stroke_width=5).set_points_as_corners(bow([-4.69, 0.85], [-4.0, 0.83], -0.35))
        self.play(*[m.FadeIn(part) for part in luck], m.FadeIn(arc), m.FadeIn(scene(7)), m.FadeIn(scene(5)))
        must = m.VGroup(words("Y: el ambiente escoge, y hay que tener", size=28, color=ORANGE).move_to([3.8, 0.2, 0]), words("un plan para cada resultado", size=28, color=ORANGE).move_to([3.8, -0.25, 0]))
        self.play(m.FadeIn(must))
        self.wait(0.8)
        for a, b, text in ((5, 6, "Derecha"), (6, 8, "Aspirar")):
            x, y = SPOTS[a]
            self.play(m.FadeIn(arrow((x, y - 0.41), (x, SPOTS[b][1] + 0.43))), m.FadeIn(words(text, size=26, color=BLUE).move_to([x - 0.75, (y + SPOTS[b][1]) / 2, 0])), m.FadeIn(scene(b)), run_time=0.7)
            self.wait(0.2)
        goals = m.VGroup(words("7 y 8 son meta:", size=26, color=GREEN).move_to([-5.6, -0.8, 0]), words("todo limpio", size=26, color=GREEN).move_to([-5.6, -1.2, 0]))
        self.play(m.FadeIn(goals), run_time=0.6)
        head = words("el plan:", size=28, color=MUTED).move_to([3.8, -0.95, 0])
        plan = m.VGroup(words("Aspirar;", size=30).move_to([3.8, -1.4, 0]), words("si quedó en 5: Derecha, Aspirar;", size=30).move_to([3.8, -1.85, 0]), words("si quedó en 7: nada", size=30).move_to([3.8, -2.3, 0]))
        self.play(m.FadeIn(head), m.FadeIn(plan))
        self.wait(0.6)

        def halo(number):
            x, y = SPOTS[number]
            return m.RoundedRectangle(width=1.75, height=0.96, corner_radius=0.12, color=AMBER, stroke_width=6).move_to([x, y, 0]).set_z_index(4)

        for line, route in ((plan[2], (1, 7)), (plan[1], (1, 5, 6, 8))):
            glow = halo(route[0])
            self.play(m.FadeIn(glow), line.animate.set_color(AMBER), run_time=0.4)
            for number in route[1:]:
                x, y = SPOTS[number]
                self.play(glow.animate.move_to([x, y, 0]), run_time=0.55)
                self.wait(0.2)
            self.play(m.FadeOut(glow), line.animate.set_color(INK), run_time=0.4)
        self.wait(0.8)
        end = words("La solución es un árbol, con un plan para cada caso", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
