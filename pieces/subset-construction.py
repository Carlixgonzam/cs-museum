import manimgx as m
from style import Piece, Machine, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

MOVES = {("0", "a"): {"0", "1"}, ("0", "b"): {"0"}, ("1", "a"): {"2"}, ("1", "b"): {"2"}}


def step(group, letter):
    return frozenset().union(*[MOVES.get((state, letter), set()) for state in group])


def name(group):
    return "".join(sorted(group))


def braces(group):
    return r"\{" + ", ".join(sorted(group)) + r"\}"


class Room(Piece):
    def construct(self):
        title = words("Seguir todos los caminos a la vez", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        guess = Machine({"0": (-5.5, 1.45), "1": (-3.6, 1.45), "2": (-1.7, 1.45)}, radius=0.36)
        parts = m.VGroup(guess.entry("0"), guess.loop("0", "a, b", size=30), guess.edge("0", "1", "a", size=30), guess.edge("1", "2", "a, b", size=30), guess.state("0", size=32), guess.state("1", size=32), guess.state("2", final=True, size=32))
        task = words("palabras con una $a$ en la penúltima letra", size=30).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(parts), m.FadeIn(task))
        doubt = words("al leer $a$ en 0 hay dos flechas posibles", size=28, color=MUTED).move_to([3.8, 1.5, 0])
        self.play(m.FadeIn(doubt))
        self.wait(1)
        sure = Machine({"0": (-5.3, -0.75), "01": (-2.1, -0.75), "012": (-2.1, -2.75), "02": (-5.3, -2.75)}, radius=0.56)
        head = m.VGroup(words("conjunto", size=28, color=MUTED).move_to([2.0, 0.75, 0]), tex("a", size=38, color=AMBER).move_to([4.0, 0.75, 0]), tex("b", size=38, color=BLUE).move_to([5.7, 0.75, 0]))
        start = frozenset("0")

        def node(group):
            return sure.state(name(group), braces(group), final="2" in group, size=28 if len(group) < 3 else 22)

        self.play(m.FadeIn(head), m.FadeIn(sure.entry("0")), m.FadeIn(node(start)))
        bends = {("0", "01"): 0.1, ("01", "02"): 0.0, ("01", "012"): 0.0, ("012", "02"): 0.0, ("02", "01"): 0.18, ("02", "0"): 0.0}
        loops = {("0", "b"): 90, ("012", "a"): 0}
        seen, queue, level = [start], [start], 0.1
        while queue:
            group = queue.pop(0)
            lights = m.VGroup(*[guess.glow(state) for state in sorted(group)])
            focus = sure.glow(name(group))
            row = tex(braces(group), size=36).move_to([2.0, level, 0])
            self.play(m.FadeIn(lights), m.FadeIn(focus), m.FadeIn(row), run_time=0.5)
            for letter, place, color in (("a", 4.0, AMBER), ("b", 5.7, BLUE)):
                target = step(group, letter)
                reached = m.VGroup(*[guess.glow(state, color=GREEN) for state in sorted(target)])
                cell = tex(braces(target), size=36, color=color).move_to([place, level, 0])
                moves = [m.FadeIn(cell), m.FadeIn(reached)]
                if target not in seen:
                    seen.append(target)
                    queue.append(target)
                    moves.append(m.FadeIn(node(target)))
                if target == group:
                    moves.append(m.FadeIn(sure.loop(name(group), letter, loops[(name(group), letter)], color=color, size=32)))
                else:
                    moves.append(m.FadeIn(sure.edge(name(group), name(target), letter, bends[(name(group), name(target))], color=color, size=32, gap=0.26)))
                self.play(m.FadeOut(lights, run_time=0.2), *moves, run_time=0.7)
                self.wait(0.2)
                self.play(m.FadeOut(reached), run_time=0.25)
            self.play(m.FadeOut(focus), run_time=0.25)
            level -= 0.62
        count = words("salieron 4 conjuntos, de $2^3 = 8$ posibles", size=30, color=GREEN).move_to([3.8, -2.6, 0])
        self.play(m.FadeIn(count))
        self.wait(1.2)
        end = words("Un conjunto de estados se puede tratar como un solo estado", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
