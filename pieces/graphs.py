import math
import manimgx as m
from style import Net, Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, INK

SPOTS = {"a": (-6.0, 1.1), "b": (-3.6, 1.8), "c": (-1.2, 1.1), "d": (-5.4, -1.3), "e": (-3.4, -0.2), "f": (-1.5, -1.3)}
TIES = [("a", "b"), ("b", "c"), ("a", "d"), ("a", "e"), ("b", "e"), ("c", "e"), ("d", "e"), ("c", "f")]
OUT = {"a": (-0.62, 0), "b": (0, 0.62), "c": (0.62, 0), "d": (-0.62, 0), "e": (0.15, -0.65), "f": (0.62, 0)}


class Room(Piece):
    def construct(self):
        title = words("Seis personas, ocho saludos de mano", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        net = Net(SPOTS, TIES, directed=False)
        base = [words("vértices: las personas, $n = 6$", size=28).move_to([3.8, 2.1, 0]), words("aristas: los saludos, $m = 8$", size=28).move_to([3.8, 1.6, 0])]
        self.play(m.FadeIn(title), m.FadeIn(base[0]), *[m.FadeIn(part) for part in (*net.balls.values(), *net.letters.values())])
        self.play(m.FadeIn(base[1]), *[m.FadeIn(line) for line in net.arcs.values()])
        self.wait(0.5)
        degree = words("grado: cuántas aristas llegan a cada uno", size=28, color=AMBER).move_to([3.8, 0.9, 0])
        counts = {name: 0 for name in SPOTS}

        def tag(name):
            x, y = SPOTS[name]
            return tex(str(counts[name]), size=36, color=AMBER).move_to([x + OUT[name][0], y + OUT[name][1], 0]).set_z_index(5)

        tags = {name: tag(name) for name in SPOTS}
        self.play(m.FadeIn(degree), *[m.FadeIn(one) for one in tags.values()])
        meter = None
        for k, (a, b) in enumerate(TIES, start=1):
            (x, y), (u, v) = SPOTS[a], SPOTS[b]
            middle = [(x + u) / 2, (y + v) / 2, 0]
            sparks = [m.Dot(middle, radius=0.1, color=AMBER).set_z_index(1) for _ in range(2)]
            self.play(net.arcs[(a, b)].animate.set_stroke(GREEN, width=7), *[m.FadeIn(one) for one in sparks], run_time=0.2)
            self.play(*[one.animate.move_to([*SPOTS[name], 0]) for one, name in zip(sparks, (a, b))], run_time=0.4)
            for name in (a, b):
                counts[name] += 1
                self.remove(tags[name])
                tags[name] = tag(name)
                self.add(tags[name])
            self.remove(*sparks)
            fresh = words(f"con {k} aristas, los grados suman {2 * k}", size=28, color=GREEN).move_to([3.8, 0.3, 0])
            if meter:
                self.remove(meter)
            self.add(fresh)
            meter = fresh
            self.wait(0.12)
        assert sum(counts.values()) == 2 * len(TIES) == 16
        law = tex(r"\sum_{v} \deg(v) = 2m", size=44, color=GREEN).move_to([3.8, -0.6, 0])
        why = words("cada arista se cuenta en sus dos puntas", size=28).move_to([3.8, -1.35, 0])
        self.play(m.FadeIn(law), m.FadeIn(why))
        self.wait(1)
        odd = [name for name in SPOTS if counts[name] % 2]
        assert len(odd) % 2 == 0
        moves = [net.balls[name].animate.set_stroke(ORANGE, width=7) for name in odd]
        count = {2: "dos", 4: "cuatro", 6: "seis"}[len(odd)]
        pair = m.VGroup(words(f"con grado impar hay {count}:", size=28, color=ORANGE).move_to([3.8, -2.1, 0]), words("siempre son una cantidad par", size=28, color=ORANGE).move_to([3.8, -2.55, 0]))
        self.play(m.FadeIn(pair), *moves)
        self.wait(1.2)
        arrows = words("si las aristas tienen dirección, son arcos", size=26, color=MUTED).move_to([-3.5, -2.35, 0])
        self.play(m.FadeIn(arrows))
        self.wait(1.4)
        end = words("Puntos y líneas: solo importa quién está con quién", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
