import math
import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

ROW, GAP, HUB, REACH = 1.35, 1.35, (-3.5, -1.55), 1.0


class Room(Piece):
    def construct(self):
        title = words("Flechas en los dos sentidos", size=36, color=MUTED).to_edge(m.UP, buff=0.5)

        def x(k):
            return -6.2 + GAP * k

        def node(name, k, color=GREEN, y=ROW):
            return m.VGroup(m.Rectangle(width=0.7, height=0.62, color=color, fill_color=color, fill_opacity=0.2, stroke_width=3), tex(rf"\mathrm{{{name}}}" if name else "", size=36) if name else m.Dot(radius=0.06, color=MUTED)).move_to([x(k), y, 0])

        def pair(a, b, color=INK):
            return m.VGroup(*[m.Arrow([p + 0.35 * d, ROW + 0.13 * d, 0], [q - 0.35 * d, ROW + 0.13 * d, 0], buff=0.03, color=color, stroke_width=3.5, tip_length=0.14, max_tip_length_to_length_ratio=0.3) for p, q, d in ((x(a), x(b), 1), (x(b), x(a), -1))])

        nodes = [node("", 0, MUTED), node("A", 1), node("B", 2), node("C", 3), node("", 4, MUTED)]
        links = [pair(k, k + 1) for k in range(4)]
        guards = words("centinelas: siempre hay alguien a cada lado", size=24, color=MUTED).move_to([-3.5, ROW + 0.75, 0])
        self.play(m.FadeIn(title), m.FadeIn(guards), *[m.FadeIn(part) for part in (*nodes, *links)])
        self.wait(0.6)
        cut = words("quitar B, si ya se está en B:", size=28, color=AMBER).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(cut), nodes[2][0].animate.set_stroke(AMBER, width=5), run_time=0.6)
        bridge = pair(1, 3, AMBER)
        self.play(nodes[2].animate.shift([0, -0.95, 0]), m.FadeOut(links[1]), m.FadeOut(links[2]), run_time=0.6)
        two = words("A y C se enlazan: 2 cambios, $O(1)$", size=28).move_to([3.8, 1.6, 0])
        self.play(m.FadeIn(bridge), m.FadeIn(two), run_time=0.6)
        self.play(m.FadeOut(nodes[2]), run_time=0.4)
        simple = m.VGroup(words("con flechas en un solo sentido habría que", size=28, color=MUTED).move_to([3.8, 1.0, 0]), words("buscar primero a A desde el comienzo: $O(n)$", size=28, color=MUTED).move_to([3.8, 0.55, 0]))
        self.play(m.FadeIn(simple))
        self.wait(1)
        put = words("poner D entre A y C: 4 enlaces, $O(1)$", size=28, color=GREEN).move_to([3.8, -0.15, 0])
        fresh = node("D", 2, AMBER, ROW - 0.95)
        self.play(m.FadeIn(put), m.FadeIn(fresh), run_time=0.5)
        self.play(m.FadeOut(bridge), fresh.animate.move_to([x(2), ROW, 0]), run_time=0.6)
        self.play(m.FadeIn(pair(1, 2, GREEN)), m.FadeIn(pair(2, 3, GREEN)), run_time=0.5)
        self.wait(0.7)
        names = ["A", "B", "C", "D", "E"]

        def spot(k, reach=REACH):
            angle = math.pi / 2 - 2 * math.pi * k / len(names)
            return [HUB[0] + 1.5 * reach * math.cos(angle), HUB[1] + reach * math.sin(angle), 0]

        balls = [m.VGroup(m.Circle(radius=0.31, color=BLUE, fill_color="#000000", fill_opacity=1, stroke_width=4), tex(rf"\mathrm{{{name}}}", size=32)).move_to(spot(k)).set_z_index(3) for k, name in enumerate(names)]
        ties = [m.Arrow(spot(k), spot(k + 1), buff=0.35, color=BLUE, stroke_width=4, tip_length=0.16, max_tip_length_to_length_ratio=0.3) for k in range(len(names))]
        ring = m.VGroup(words("circular: el último apunta al primero,", size=28, color=BLUE).move_to([3.8, -0.95, 0]), words("y los turnos se reparten sin terminar nunca", size=28, color=BLUE).move_to([3.8, -1.4, 0]))
        self.play(*[m.FadeIn(part) for part in (*balls, *ties)], m.FadeIn(ring))
        halo = m.Circle(radius=0.42, color=AMBER, stroke_width=6).move_to(spot(0)).set_z_index(4)
        turn = words("turno", size=26, color=AMBER).move_to([HUB[0], HUB[1], 0])
        self.play(m.FadeIn(halo), m.FadeIn(turn), run_time=0.4)
        for k in range(1, 8):
            self.play(halo.animate.move_to(spot(k)), run_time=0.35)
            self.wait(0.08)
        use = words("así se reparte un procesador entre programas", size=28, color=MUTED).move_to([3.8, -2.2, 0])
        self.play(m.FadeIn(use))
        self.wait(1.4)
        end = words("Saber quién va antes ahorra volver a empezar", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
