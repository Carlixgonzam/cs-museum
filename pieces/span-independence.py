import manimgx as m
from style import Piece, Plane, tex, words, MUTED, BLUE, TEAL, AMBER, RED, GREEN

V = (1.5, 0.5)
W = (-0.5, 1)
ALIGNED = (-0.75, -0.25)
STEPS = range(-4, 5)


def combine(a, b, w):
    return a * V[0] + b * w[0], a * V[1] + b * w[1]


class Room(Piece):
    def construct(self):
        plane = Plane(center=(-2.9, -0.3), unit=0.85)
        title = words("¿Hasta dónde llegan las combinaciones de dos vectores?", size=34, color=MUTED).to_edge(m.UP, buff=0.45)
        self.play(m.FadeIn(title))
        v = plane.arrow(*V, BLUE).set_z_index(3)
        w = plane.arrow(*W, TEAL).set_z_index(3)
        v_name = tex("v", size=40, color=BLUE).next_to(v.get_end(), m.DOWN, buff=0.15).set_z_index(3)
        w_name = tex("w", size=40, color=TEAL).next_to(w.get_end(), m.UP, buff=0.12).set_z_index(3)
        self.play(m.GrowArrow(v), m.FadeIn(v_name))
        self.play(m.GrowArrow(w), m.FadeIn(w_name))

        second = plane.arrow(*combine(1, 1, W), TEAL, start=V)
        total = plane.arrow(*combine(1, 1, W), AMBER)
        total_name = tex("v + w", size=36, color=AMBER).next_to(total.get_end(), m.UR, buff=0.1)
        self.play(m.GrowArrow(second))
        self.play(m.GrowArrow(total), m.FadeIn(total_name))
        self.wait(1.2)
        self.play(m.FadeOut(second), m.FadeOut(total), m.FadeOut(total_name))

        pairs = []
        for a in STEPS:
            for b in STEPS:
                x, y = combine(a, b, W)
                if abs(x) <= 4.1 and abs(y) <= 3.1:
                    pairs.append((a, b))
        pairs.sort(key=lambda p: p[0] ** 2 + p[1] ** 2)
        dots = m.VGroup(*[m.Dot(plane.at(*combine(a, b, W)), radius=0.06, color=AMBER) for a, b in pairs])
        formula = tex("a\\,v + b\\,w", size=48, color=AMBER).move_to([4.2, 1.3, 0])
        self.play(m.FadeIn(formula), m.LaggedStart(*[m.FadeIn(d) for d in dots], lag_ratio=0.04), run_time=3)
        full = words("con $a, b \\in \\mathbb{R}$: todo el plano", size=32, color=GREEN).move_to([4.2, 0.3, 0])
        free = words("independientes", size=38, color=GREEN).move_to([4.2, -0.6, 0])
        self.play(m.FadeIn(full))
        self.play(m.FadeIn(free))
        self.wait(2.2)

        self.play(m.FadeOut(full), m.FadeOut(free), m.FadeOut(w_name))
        flat = plane.arrow(*ALIGNED, TEAL).set_z_index(3)
        flat_name = tex("w", size=40, color=TEAL).next_to(flat.get_end(), m.DOWN, buff=0.15).set_z_index(3)
        landed = []
        for a, b in pairs:
            x, y = combine(a, b, ALIGNED)
            x = max(-3.75, min(3.75, x))
            landed.append(plane.at(x, x * V[1] / V[0]))
        self.play(
            m.Transform(w, flat),
            *[d.animate.move_to(spot) for d, spot in zip(dots, landed)],
            run_time=2.6,
        )
        line = m.Line(plane.at(-4.05, -1.35), plane.at(4.05, 1.35), color=RED, stroke_width=3)
        collapsed = words("solo una recta", size=34, color=RED).move_to([4.2, 0.3, 0])
        why = tex("w = -\\tfrac{1}{2}\\, v", size=44, color=RED).move_to([4.2, -0.6, 0])
        bound = words("dependientes", size=38, color=RED).move_to([4.2, -1.6, 0])
        self.play(m.Create(line), m.FadeIn(flat_name), m.FadeIn(collapsed))
        self.play(m.FadeIn(why))
        self.play(m.FadeIn(bound))
        self.wait(3)
