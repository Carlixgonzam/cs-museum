import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

NAMES = {"B": "B_{1,1}", "P": "P_{1,2}", "R": "P_{2,1}"}


def literal(sign):
    return (r"\lnot " if sign[0] == "-" else "") + NAMES[sign[-1]]


class Card:
    def __init__(self, signs, x, y, color=INK):
        self.signs = signs
        parts = []
        for k, sign in enumerate(signs):
            parts += ([r"\lor"] if k else []) + [literal(sign)]
        self.body = tex(*parts, size=36, color=color).move_to([x, y, 0])
        self.frame = m.RoundedRectangle(width=self.body.width + 0.4, height=0.72, corner_radius=0.12, color=color, stroke_width=3).move_to([x, y, 0])
        self.all = m.VGroup(self.frame, self.body)

    def part(self, sign):
        return self.body[2 * self.signs.index(sign)]

    def foot(self):
        x, y, _ = self.frame.get_center()
        return [x, y - 0.36, 0]


class Room(Piece):
    def construct(self):
        title = words("Probar algo suponiendo lo contrario", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        law = tex(r"\frac{A \lor B \qquad \lnot B \lor C}{A \lor C}", size=40).move_to([3.8, 1.75, 0])
        meaning = words("dos opuestos se cancelan, el resto se junta", size=28, color=MUTED).move_to([3.8, 0.95, 0])
        self.play(m.FadeIn(title), m.FadeIn(law), m.FadeIn(meaning))
        self.wait(1)
        known = m.VGroup(tex(r"B_{1,1} \Leftrightarrow (P_{1,2} \lor P_{2,1})", size=36).move_to([-4.2, 2.3, 0]), tex(r"\lnot B_{1,1}", size=36).move_to([-1.4, 2.3, 0]), words("$B$: hay brisa, $P$: hay hoyo", size=26, color=MUTED).move_to([-3.5, 1.75, 0]))
        story = words("no hay brisa; ¿está libre [1,2]?", size=28, color=BLUE).move_to([3.8, 0.35, 0])
        self.play(m.FadeIn(known), m.FadeIn(story))
        self.wait(1)
        cards = [Card(["-R", "B"], -5.5, 1.0), Card(["-B", "P", "R"], -2.2, 1.0), Card(["-P", "B"], -3.7, -0.15), Card(["-B"], -1.2, -0.15)]
        change = words("todo se escribe en cláusulas", size=28, color=MUTED).move_to([3.8, -0.15, 0])
        self.play(m.FadeIn(change), m.LaggedStart(*[m.FadeIn(card.all) for card in cards], lag_ratio=0.25), run_time=1.5)
        self.wait(0.6)
        guess = Card(["P"], -6.0, -0.15, AMBER)
        suppose = words("se supone que no: que ahí hay un hoyo", size=28, color=AMBER).move_to([3.8, -0.65, 0])
        self.play(m.FadeIn(suppose), m.FadeIn(guess.all))
        self.wait(0.9)

        def clash(one, two, sign, low):
            other = sign[1:] if sign[0] == "-" else "-" + sign
            a, b = one.part(sign), two.part(other)
            self.play(a.animate.set_color(RED), b.animate.set_color(RED), one.frame.animate.set_color(RED), two.frame.animate.set_color(RED), run_time=0.5)
            cuts = m.VGroup(*[m.Line([part.get_center()[0] - part.width / 2 - 0.05, part.get_center()[1] - 0.16, 0], [part.get_center()[0] + part.width / 2 + 0.05, part.get_center()[1] + 0.16, 0], color=RED, stroke_width=4) for part in (a, b)])
            self.play(m.FadeIn(cuts), run_time=0.4)
            return m.VGroup(*[m.Line(card.foot(), low, color=MUTED, stroke_width=3) for card in (one, two)])

        links = clash(guess, cards[2], "P", [-4.85, -1.14, 0])
        result = Card(["B"], -4.85, -1.5)
        self.play(m.FadeIn(links), m.FadeIn(result.all), run_time=0.7)
        told = words("entonces debería haber brisa", size=28).move_to([3.8, -1.15, 0])
        self.play(m.FadeIn(told), run_time=0.6)
        self.wait(0.9)
        links = clash(result, cards[3], "B", [-3.0, -2.36, 0])
        empty = m.Square(side_length=0.48, color=RED, fill_color=RED, fill_opacity=0.35, stroke_width=5).move_to([-3.0, -2.6, 0])
        self.play(m.FadeIn(links), m.FadeIn(empty), run_time=0.7)
        nothing = words("pero no la hay: cláusula vacía, imposible", size=28, color=RED).move_to([3.8, -1.65, 0])
        self.play(m.FadeIn(nothing), run_time=0.6)
        self.wait(1)
        proof = tex(r"KB \models \lnot P_{1,2}", size=40, color=GREEN).move_to([3.8, -2.25, 0])
        self.play(m.FadeIn(proof))
        self.wait(0.8)
        blind = words("a ciegas, la primera vuelta saca 7 cláusulas", size=28, color=MUTED).move_to([3.8, -2.9, 0])
        self.play(m.FadeIn(blind))
        self.wait(1.4)
        end = words("Si lo contrario es imposible, era verdad", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
