import manimgx as m
from style import Piece, flight, bow, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

PLACES = {"WA": (-6.1, 0.35), "NT": (-4.35, 1.75), "SA": (-3.95, -0.3), "Q": (-2.2, 1.55), "NSW": (-1.2, -0.55), "V": (-2.6, -2.2)}
LINKS = [("WA", "NT"), ("WA", "SA"), ("NT", "SA"), ("NT", "Q"), ("SA", "Q"), ("SA", "NSW"), ("SA", "V"), ("Q", "NSW"), ("NSW", "V")]
SHADES = {"rojo": RED, "verde": GREEN, "azul": BLUE}


class Room(Piece):
    def construct(self):
        title = words("Colorear el mapa de Australia con tres colores", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        links = m.VGroup(*[m.Line([*PLACES[a], 0], [*PLACES[b], 0], color=MUTED, stroke_width=3) for a, b in LINKS])
        boxes, dots = m.VGroup(), {}
        for name, (x, y) in PLACES.items():
            boxes.add(m.VGroup(m.RoundedRectangle(width=1.25, height=0.95, corner_radius=0.15, color=INK, fill_color="#000000", fill_opacity=1, stroke_width=3).move_to([x, y, 0]), words(name, size=28).move_to([x, y + 0.2, 0])).set_z_index(2))
            for k, (shade, color) in enumerate(SHADES.items()):
                dots[(name, shade)] = m.Dot([x + 0.32 * (k - 1), y - 0.2, 0], radius=0.11, color=color).set_z_index(4)
        rule = words("dos regiones vecinas no pueden ser iguales", size=28).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(links), m.FadeIn(boxes), *[m.FadeIn(dot) for dot in dots.values()], m.FadeIn(rule))
        self.wait(0.6)

        def strike(name, *shades, extra=()):
            self.play(*[m.FadeOut(dots.pop((name, shade))) for shade in shades], *extra, run_time=0.6)

        first = words("se escoge WA rojo y Q verde", size=28, color=AMBER).move_to([3.8, 1.55, 0])
        self.play(m.FadeIn(first))
        strike("WA", "verde", "azul")
        self.play(*[m.FadeOut(dots.pop((name, "rojo"))) for name in ("NT", "SA")], run_time=0.6)
        strike("Q", "rojo", "azul")
        self.play(*[m.FadeOut(dots.pop((name, "verde"))) for name in ("NT", "SA", "NSW")], run_time=0.6)
        self.wait(0.5)
        law = m.VGroup(words("$X \\to Y$ es consistente si a cada valor de $X$", size=28, color=GREEN).move_to([3.8, 0.8, 0]), words("le queda alguno posible en $Y$", size=28, color=GREEN).move_to([3.8, 0.35, 0]))
        self.play(m.FadeIn(law))
        self.wait(0.8)
        checks = [("V", "NSW", None, "sí"), ("SA", "NSW", None, "sí"), ("NSW", "SA", "azul", "NSW pierde azul"), ("V", "NSW", "rojo", "V pierde rojo"), ("SA", "NT", "azul", "SA pierde azul")]
        for k, (tail, head, lost, text) in enumerate(checks):
            a, b = PLACES[tail], PLACES[head]
            arrow = flight(bow(a, b, 0.0, 0.72, 0.72), AMBER, 7, 0.24).set_z_index(3)
            y = -0.35 - 0.48 * k
            color = INK if lost is None else RED
            row = m.VGroup(tex(rf"\text{{{tail}}} \to \text{{{head}}}", size=34, color=AMBER).move_to([2.6, y, 0]), words(text, size=28, color=color).move_to([5.2, y, 0]))
            self.play(m.FadeIn(arrow), m.FadeIn(row), run_time=0.6)
            self.wait(0.35)
            if lost:
                ring = m.Circle(radius=0.19, color=RED, stroke_width=4).move_to(dots[(tail, lost)].get_center()).set_z_index(5)
                self.play(m.FadeIn(ring), run_time=0.3)
                self.play(m.FadeOut(dots.pop((tail, lost))), m.FadeOut(ring), run_time=0.5)
                self.wait(0.25)
            if k == 2:
                again = words("NSW cambió: hay que volver a mirar a V", size=28, color=MUTED).move_to([-3.9, -3.05, 0])
                self.play(m.FadeIn(again))
                self.wait(0.4)
            self.play(m.FadeOut(arrow), run_time=0.25)
        x, y = PLACES["SA"]
        dead = m.RoundedRectangle(width=1.25, height=0.95, corner_radius=0.15, color=RED, stroke_width=8).move_to([x, y, 0]).set_z_index(5)
        stop = words("SA se quedó sin colores: hay que devolverse", size=28, color=RED).move_to([3.8, -2.95, 0])
        self.play(m.FadeIn(dead), m.FadeIn(stop))
        self.wait(1.4)
        end = words("El error se ve antes de colorear la tercera región", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
