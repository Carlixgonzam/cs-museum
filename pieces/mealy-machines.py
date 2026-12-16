import manimgx as m
from style import Piece, Machine, tape, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

WORD = "aabab"
SHORT = {("A", "a"): ("B", "0"), ("A", "b"): ("A", "0"), ("B", "a"): ("B", "0"), ("B", "b"): ("A", "1")}
LONG = {("A", "a"): "B", ("A", "b"): "A", ("B", "a"): "B", ("B", "b"): "C", ("C", "a"): "B", ("C", "b"): "A"}
LEFT, SIDE = 2.95, 0.62


class Room(Piece):
    def construct(self):
        title = words("La misma tarea con dos máquinas", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        task = words("responder 1 cada vez que aparece $ab$", size=30).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(task))
        mealy = Machine({"A": (-5.0, 1.25), "B": (-2.2, 1.25)}, radius=0.44)
        first = m.VGroup(words("Mealy", size=30, color=BLUE).move_to([-6.4, 2.45, 0]), mealy.entry("A"), mealy.state("A"), mealy.state("B"), mealy.loop("A", "b / 0", size=30), mealy.loop("B", "a / 0", size=30), mealy.edge("A", "B", "a / 0", 0.16, size=30), mealy.edge("B", "A", "b / 1", 0.16, color=GREEN, size=30))
        self.play(m.FadeIn(first))
        arrow = words("la respuesta va en la flecha", size=28, color=BLUE).move_to([3.8, 1.45, 0])
        self.play(m.FadeIn(arrow))
        self.wait(1)
        moore = Machine({"A": (-5.6, -1.55), "B": (-3.5, -1.55), "C": (-1.4, -1.55)}, radius=0.48)
        second = m.VGroup(words("Moore", size=30, color=ORANGE).move_to([-6.5, -0.3, 0]), moore.entry("A"), moore.state("A", "A / 0", size=28), moore.state("B", "B / 0", size=28), moore.state("C", "C / 1", size=28, color=GREEN), moore.loop("A", "b", size=30), moore.loop("B", "a", size=30), moore.edge("A", "B", "a", size=30), moore.edge("B", "C", "b", 0.14, size=30), moore.edge("C", "B", "a", 0.14, size=30, gap=0.22), moore.edge("C", "A", "b", 0.56, size=30, gap=0.24))
        self.play(m.FadeIn(second))
        state = words("la respuesta va en el estado", size=28, color=ORANGE).move_to([3.8, 0.95, 0])
        self.play(m.FadeIn(state))
        self.wait(1)
        rows = {"entrada": (0.1, INK), "Mealy": (-0.75, BLUE), "Moore": (-1.6, ORANGE)}
        names = m.VGroup(*[words(name, size=28, color=color).move_to([1.95, y, 0]) for name, (y, color) in rows.items()])
        entry = tape(WORD, LEFT + SIDE, 0.1, SIDE)
        boxes = m.VGroup(tape(" " * 5, LEFT + SIDE, -0.75, SIDE), tape(" " * 6, LEFT, -1.6, SIDE))
        self.play(m.FadeIn(names), m.FadeIn(entry), m.FadeIn(boxes))
        one, two = "A", "A"
        lights = [mealy.glow("A"), moore.glow("A")]

        def answer(text, k, y):
            return tex(text, size=38, color=GREEN if text == "1" else INK).move_to([LEFT + SIDE * (k + 0.5), y, 0])

        self.play(m.FadeIn(lights[0]), m.FadeIn(lights[1]), m.FadeIn(answer("0", 0, -1.6)))
        self.wait(0.4)
        for k, letter in enumerate(WORD):
            one, reply = SHORT[(one, letter)]
            two = LONG[(two, letter)]
            self.play(lights[0].animate.move_to(mealy.at(one)), lights[1].animate.move_to(moore.at(two)), entry[k][1].animate.set_color(AMBER), m.FadeIn(answer(reply, k + 1, -0.75)), m.FadeIn(answer("1" if two == "C" else "0", k + 1, -1.6)), run_time=0.8)
            self.wait(0.4)
        same = words("desde la primera letra responden igual", size=28, color=GREEN).move_to([3.8, -2.35, 0])
        size = words("Mealy usa 2 estados y Moore, 3", size=30, color=AMBER).move_to([3.8, -2.95, 0])
        self.play(m.FadeIn(same))
        self.play(m.FadeIn(size))
        self.wait(1.2)
        end = words("Con la respuesta en la flecha, a veces sobra un estado", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
