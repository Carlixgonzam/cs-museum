import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, AMBER, GREEN, PURPLE

P = 7
A = 3


class Room(Piece):
    def construct(self):
        title = words("Los números del 1 al 6, módulo 7", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        base = m.VGroup(*[tex(str(k), size=46) for k in range(1, P)]).arrange(m.RIGHT, buff=0.8).move_to(m.UP * 1.7)
        self.play(m.FadeIn(title))
        self.play(m.LaggedStart(*[m.FadeIn(t) for t in base], lag_ratio=0.1))
        self.wait(0.6)

        times = tex(r"\times 3", size=40, color=BLUE).next_to(base, m.LEFT, buff=0.6).shift(m.DOWN * 0.7)
        image = m.VGroup(*[tex(str(A * k % P), size=46, color=BLUE) for k in range(1, P)])
        for item, top in zip(image, base):
            item.move_to(top.get_center() + m.DOWN * 1.4)
        self.play(m.FadeIn(times))
        self.play(*[m.TransformFromCopy(top, item) for top, item in zip(base, image)], run_time=1.5)
        same = words("los mismos números, en otro orden", size=32, color=BLUE).next_to(image, m.DOWN, buff=0.5)
        self.play(m.FadeIn(same))
        self.wait(1)

        product = tex(r"3^6 \cdot 6! \equiv 6!", r"\quad\Longrightarrow\quad", r"3^6 \equiv 1 \pmod 7", size=42).move_to(m.DOWN * 1.4)
        product[2].set_color(AMBER)
        self.play(m.Write(product))
        fermat = words("Fermat: $a^{p-1} \\equiv 1 \\pmod p$", size=34, color=AMBER).to_edge(m.DOWN, buff=0.5)
        self.play(m.FadeIn(fermat))
        self.wait(2)

        self.play(m.FadeOut(image), m.FadeOut(times), m.FadeOut(same), m.FadeOut(product), m.FadeOut(fermat))
        wilson_title = words("Ahora cada número con su inverso", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, wilson_title))
        pairs = [(2, 4, TEAL), (3, 5, PURPLE)]
        links = m.VGroup()
        for a, b, color in pairs:
            arc = m.ArcBetweenPoints(base[a - 1].get_top() + m.UP * 0.1, base[b - 1].get_top() + m.UP * 0.1, angle=-1.6, color=color, stroke_width=3)
            links.add(arc)
            base[a - 1].set_color(color)
            base[b - 1].set_color(color)
            self.play(m.Create(arc), run_time=0.8)
            self.wait(0.3)
        notes = m.VGroup(
            tex(r"2 \cdot 4 \equiv 1", size=36, color=TEAL),
            tex(r"3 \cdot 5 \equiv 1", size=36, color=PURPLE),
        ).arrange(m.RIGHT, buff=1.2).move_to(m.UP * 0.4)
        self.play(m.FadeIn(notes))
        alone = m.VGroup(base[0], base[5])
        self.play(alone.animate.set_color(AMBER))
        alone_text = words("1 y 6 son su propio inverso", size=32, color=AMBER).move_to(m.DOWN * 0.6)
        self.play(m.FadeIn(alone_text))
        self.wait(1)

        wilson = tex(r"6! \equiv 1 \cdot 6 \equiv -1 \pmod 7", size=44).move_to(m.DOWN * 1.7)
        self.play(m.Write(wilson))
        rule = words("Wilson: $(p-1)! \\equiv -1 \\pmod p$", size=34, color=AMBER).to_edge(m.DOWN, buff=0.5)
        self.play(m.FadeIn(rule))
        self.wait(3)
