import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

FACTS = {
    "american": (("Americano", "West"), -6.05, -1.75),
    "missile": (("Misil", "M$_1$"), -4.35, -1.75),
    "owns": (("Tiene", "Nono, M$_1$"), -2.65, -1.75),
    "enemy": (("Enemigo", "Nono, América"), -0.85, -1.75),
    "weapon": (("Arma", "M$_1$"), -4.35, 0.15),
    "sells": (("Vende", "West, M$_1$, Nono"), -2.6, 0.15),
    "hostile": (("Hostil", "Nono"), -0.85, 0.15),
    "criminal": (("Criminal", "West"), -3.5, 2.0),
}
WIDE, TALL = 1.58, 0.84


class Room(Piece):
    def construct(self):
        title = words("¿Es West un criminal?", size=36, color=MUTED).to_edge(m.UP, buff=0.5)

        def box(name, color):
            (top, low), x, y = FACTS[name]
            return m.VGroup(m.RoundedRectangle(width=WIDE, height=TALL, corner_radius=0.12, color=color, fill_color="#000000", fill_opacity=1, stroke_width=4).move_to([x, y, 0]), words(top, size=26, color=color).move_to([x, y + 0.17, 0]), words(low, size=20).move_to([x, y - 0.2, 0])).set_z_index(3)

        def link(low, high, color=GREEN):
            _, a, b = FACTS[low]
            _, c, d = FACTS[high]
            if low == "american":
                return m.VMobject(color=color, stroke_width=4).set_points_as_corners([[a, b + TALL / 2, 0], [a, 0.7, 0], [c - 0.55, d - TALL / 2, 0]])
            shift = {"weapon": -0.2, "sells": 0.2, "hostile": 0.55}.get(low, 0) if high == "criminal" else 0
            return m.Line([a, b + TALL / 2, 0], [c + shift, d - TALL / 2, 0], color=color, stroke_width=4)

        start = ["american", "missile", "owns", "enemy"]
        know = words("lo que se sabe", size=28, color=MUTED).move_to([-3.5, -2.55, 0])
        self.play(m.FadeIn(title), m.LaggedStart(*[m.FadeIn(box(name, INK)) for name in start], lag_ratio=0.3), m.FadeIn(know), run_time=1.6)
        laws = {
            "crime": (r"\text{Americano}(x) \land \text{Arma}(y) \land \text{Vende}(x, y, z)", 2.1),
            "rest": (r"\land \; \text{Hostil}(z) \Rightarrow \text{Criminal}(x)", 1.65),
            "weapon": (r"\text{Misil}(x) \Rightarrow \text{Arma}(x)", 1.05),
            "sells": (r"\text{Misil}(x) \land \text{Tiene}(\text{Nono}, x)", 0.5),
            "more": (r"\Rightarrow \text{Vende}(\text{West}, x, \text{Nono})", 0.08),
            "hostile": (r"\text{Enemigo}(x, \text{América}) \Rightarrow \text{Hostil}(x)", -0.45),
        }
        rows = {key: tex(text, size=31).move_to([3.8, y, 0]) for key, (text, y) in laws.items()}
        self.play(m.LaggedStart(*[m.FadeIn(row) for row in rows.values()], lag_ratio=0.2), run_time=1.6)
        self.wait(1)
        first = words("primera vuelta:", size=28, color=GREEN).move_to([2.0, -1.15, 0])
        self.play(m.FadeIn(first), run_time=0.5)
        shown = None
        for keys, gives, needs, swap in ((("weapon",), "weapon", ["missile"], r"\{x/M_1\}"), (("sells", "more"), "sells", ["missile", "owns"], r"\{x/M_1\}"), (("hostile",), "hostile", ["enemy"], r"\{x/\text{Nono}\}")):
            fresh = tex(swap, size=31, color=AMBER).move_to([5.0, -1.15, 0])
            self.play(*[rows[key].animate.set_color(AMBER) for key in keys], *([m.FadeOut(shown)] if shown else []), m.FadeIn(fresh), run_time=0.5)
            shown = fresh
            self.play(*[m.FadeIn(link(need, gives)) for need in needs], m.FadeIn(box(gives, GREEN)), run_time=0.7)
            self.wait(0.5)
            self.play(*[rows[key].animate.set_color(INK) for key in keys], run_time=0.25)
        second = words("segunda vuelta:", size=28, color=GREEN).move_to([2.0, -1.65, 0])
        swap = tex(r"\{x/\text{West}, \; y/M_1, \; z/\text{Nono}\}", size=31, color=AMBER).move_to([5.0, -1.65, 0])
        self.play(m.FadeIn(second), m.FadeIn(swap), rows["crime"].animate.set_color(AMBER), rows["rest"].animate.set_color(AMBER), run_time=0.6)
        self.play(*[m.FadeIn(link(need, "criminal")) for need in ("american", "weapon", "sells", "hostile")], m.FadeIn(box("criminal", GREEN)), run_time=0.8)
        self.wait(1)
        self.play(rows["crime"].animate.set_color(INK), rows["rest"].animate.set_color(INK), run_time=0.3)
        back = words("Prolog va al revés, desde la pregunta:", size=28, color=BLUE).move_to([3.8, -2.25, 0])
        self.play(m.FadeIn(back), run_time=0.6)
        walk = ["criminal", "american", "weapon", "missile", "sells", "missile", "owns", "hostile", "enemy"]
        ring = m.RoundedRectangle(width=WIDE + 0.16, height=TALL + 0.16, corner_radius=0.16, color=BLUE, stroke_width=7).move_to([*FACTS["criminal"][1:], 0]).set_z_index(5)
        self.play(m.FadeIn(ring), run_time=0.4)
        for name in walk[1:]:
            self.play(ring.animate.move_to([*FACTS[name][1:], 0]), run_time=0.35)
            self.wait(0.15)
        reply = m.VGroup(words("?- criminal(X).", size=30, color=BLUE), words("X = west", size=30, color=GREEN)).arrange(m.RIGHT, buff=0.6).move_to([3.8, -2.75, 0])
        self.play(m.FadeIn(reply), m.FadeOut(ring))
        self.wait(1.4)
        end = words("Las mismas reglas sirven para cualquier nombre", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
