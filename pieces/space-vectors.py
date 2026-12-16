import manimgx as m
from style import Piece, Space, grow, tex, words, MUTED, BLUE, TEAL, AMBER, RED, GREEN

V = (1, 2, 2)


class Room(Piece):
    def construct(self):
        space = Space(center=(-3.55, -1.1), unit=1.2, turn=25)
        title = words("Tres números para llegar a un punto", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(space.floor(2), space.axes(reach=2.1, height=2.5))
        names = m.VGroup(
            space.label("x", (2.1, 0, 0), size=32, color=MUTED),
            space.label("y", (0, 2.1, 0), size=32, color=MUTED),
            space.label("z", (0, 0, 2.5), size=32, color=MUTED),
        )
        self.play(m.FadeIn(title), m.FadeIn(axes), m.FadeIn(names))
        value = tex("v = (", "1", ",\\,", "2", ",\\,", "2", ")", size=50).move_to([3.7, 2.0, 0])
        value[1].set_color(RED)
        value[3].set_color(TEAL)
        value[5].set_color(BLUE)
        steps = [
            space.arrow((1, 0, 0), RED),
            space.arrow((1, 2, 0), TEAL, start=(1, 0, 0)),
            space.arrow((1, 2, 2), BLUE, start=(1, 2, 0)),
        ]
        self.play(m.FadeIn(value[0], value[2], value[4], value[6]))
        for step, k in zip(steps, (1, 3, 5)):
            self.add(step)
            self.play(step.grown.animate.set_value(1), m.FadeIn(value[k]), run_time=0.9)
        v = space.arrow(V, AMBER, width=8, layer=5)
        grow(self, v)
        self.wait(0.4)
        self.play(space.turn.animate.set_value(48), run_time=2.6)

        ground = space.line((0, 0, 0), (1, 2, 0), GREEN, 5, layer=2)
        first = space.patch([(0, 0, 0), (1, 0, 0), (1, 2, 0)], GREEN, 0.25)
        base = tex(r"\sqrt{1^2 + 2^2} = \sqrt{5}", size=42, color=GREEN).move_to([3.7, 0.8, 0])
        base_note = words("Pitágoras en el piso", size=28, color=MUTED).next_to(base, m.DOWN, buff=0.2)
        self.play(m.FadeIn(first), m.FadeIn(ground))
        self.play(m.FadeIn(base), m.FadeIn(base_note))
        self.wait(1.2)
        second = space.patch([(0, 0, 0), (1, 2, 0), V], AMBER, 0.25)
        whole = tex(r"\sqrt{5 + 2^2} = 3", size=42, color=AMBER).move_to([3.7, -0.7, 0])
        whole_note = words("y otra vez, de pie", size=28, color=MUTED).next_to(whole, m.DOWN, buff=0.2)
        self.play(m.FadeOut(first), m.FadeIn(second))
        self.play(m.FadeIn(whole), m.FadeIn(whole_note))
        self.play(space.turn.animate.set_value(20), run_time=2.6)
        norm = tex(r"\lVert v \rVert = \sqrt{x^2 + y^2 + z^2}", size=46).move_to([3.7, -2.2, 0])
        end = words("El largo se mide igual que en el plano", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end), m.FadeIn(norm))
        self.wait(3)
