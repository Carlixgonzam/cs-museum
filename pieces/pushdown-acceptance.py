import manimgx as m
from style import Piece, Machine, tape, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

STACK, BASE = -2.0, -2.8
LEFT, SIDE = -5.6, 0.62


def plate(k, letter="A"):
    spot = [STACK, BASE + 0.29 + 0.54 * k, 0]
    color = BLUE if letter == "A" else GREEN
    return m.VGroup(m.Rectangle(width=0.95, height=0.48, color=color, fill_color=color, fill_opacity=0.6, stroke_width=2).move_to(spot), tex(letter, size=32).move_to(spot))


class Room(Piece):
    def construct(self):
        title = words("Dos maneras de decir que sí", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        goal = tex(r"L = \{ a^n b^m \mid n \ge m \}", size=44).move_to([3.8, 2.05, 0])
        machine = Machine({"i": (-6.1, 1.0), "p": (-4.5, 1.0), "q": (-2.7, 1.0), "r": (-0.9, 1.0)}, radius=0.42)
        enter = machine.entry("p", 225)
        final = machine.state("q", final=True)
        core = m.VGroup(machine.state("p"), machine.loop("p", r"a: \text{ pone } A", size=28), machine.edge("p", "q", r"\lambda", size=30), machine.loop("q", r"b: \text{ quita } A", size=28))
        walls = m.VMobject(color=MUTED, stroke_width=4).set_points_as_corners([[STACK - 0.58, BASE + 2.1, 0], [STACK - 0.58, BASE, 0], [STACK + 0.58, BASE, 0], [STACK + 0.58, BASE + 2.1, 0]])
        label = words("pila", size=28, color=MUTED).move_to([STACK + 1.1, BASE + 0.25, 0])
        self.play(m.FadeIn(title), m.FadeIn(goal), m.FadeIn(core), m.FadeIn(final), m.FadeIn(enter), m.FadeIn(walls), m.FadeIn(label))
        self.wait(0.6)
        cells = tape("aab", LEFT, -1.3, SIDE)
        pointer = m.Triangle(color=AMBER, fill_color=AMBER, fill_opacity=1, stroke_width=0).scale(0.13).move_to([LEFT + SIDE / 2, -1.78, 0])
        glow = machine.glow("p")
        self.play(m.FadeIn(cells), m.FadeIn(pointer), m.FadeIn(glow))
        stack = []

        def drop(letter):
            fresh = plate(len(stack), letter).shift([0, 0.5, 0])
            stack.append(fresh)
            self.add(fresh)
            return fresh.animate.shift([0, -0.5, 0])

        def read(pace):
            for k in range(2):
                self.play(drop("A"), pointer.animate.move_to([LEFT + SIDE * (k + 1.5), -1.78, 0]), run_time=pace)
                self.wait(0.15)
            self.play(glow.animate.move_to(machine.at("q")), run_time=pace)
            self.play(m.FadeOut(stack.pop()), pointer.animate.move_to([LEFT + SIDE * 3.5, -1.78, 0]), run_time=pace)
            self.wait(0.3)

        read(0.6)
        first = m.VGroup(words("por estado final: sí, paró en $q$", size=28, color=GREEN).move_to([3.8, 1.2, 0]), words("por pila vacía: no, queda una $A$", size=28, color=RED).move_to([3.8, 0.7, 0]))
        self.play(m.FadeIn(first[0]))
        self.play(m.FadeIn(first[1]))
        self.wait(1.1)
        plan = words("para aceptar por pila vacía se agrega:", size=28, color=MUTED).move_to([3.8, -0.1, 0])
        steps = m.VGroup(words("una marca $Z$ en el fondo, al empezar", size=28, color=GREEN).move_to([3.8, -0.6, 0]), words("un estado que vacía la pila, al final", size=28, color=GREEN).move_to([3.8, -1.1, 0]))
        self.play(m.FadeOut(stack.pop()), m.FadeOut(glow), m.FadeOut(enter), m.FadeOut(pointer), m.FadeIn(plan), run_time=0.6)
        self.play(m.FadeIn(machine.state("i", color=GREEN)), m.FadeIn(machine.entry("i", 225, color=GREEN)), m.FadeIn(machine.edge("i", "p", r"\text{pone } Z", color=GREEN, size=28, gap=-0.68)), m.FadeIn(steps[0]))
        self.wait(0.5)
        self.play(m.FadeIn(machine.state("r", color=GREEN)), m.FadeIn(machine.edge("q", "r", r"\lambda", color=GREEN, size=30)), m.FadeIn(machine.loop("r", r"\text{quita todo}", color=GREEN, size=28)), m.FadeIn(machine.state("q")), m.FadeOut(final), m.FadeIn(steps[1]))
        self.wait(0.6)
        glow = machine.glow("i")
        pointer.move_to([LEFT + SIDE / 2, -1.78, 0])
        self.play(m.FadeIn(glow), m.FadeIn(pointer), run_time=0.4)
        self.play(drop("Z"), glow.animate.move_to(machine.at("p")), run_time=0.6)
        read(0.4)
        self.play(glow.animate.move_to(machine.at("r")), run_time=0.5)
        while stack:
            self.play(m.FadeOut(stack.pop()), run_time=0.45)
        done = words("pila vacía: ahora sí", size=30, color=GREEN).move_to([3.8, -1.75, 0])
        self.play(m.FadeIn(done))
        self.wait(0.8)
        back = m.VGroup(words("y al revés: si arriba aparece $Z$,", size=28, color=AMBER).move_to([3.8, -2.45, 0]), words("se pasa a un estado final nuevo", size=28, color=AMBER).move_to([3.8, -2.9, 0]))
        self.play(m.FadeIn(back))
        self.wait(1.3)
        end = words("Las dos formas aceptan los mismos lenguajes", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
