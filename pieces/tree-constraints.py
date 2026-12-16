import manimgx as m
from style import Piece, flight, bow, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

PLACES = {"A": (-6.0, 2.05), "B": (-4.5, 1.05), "C": (-6.0, 0.05), "D": (-2.5, 1.05), "E": (-1.0, 2.05), "F": (-1.0, 0.05)}
PARENT = {"B": "A", "C": "B", "D": "B", "E": "D", "F": "D"}
PAINT = {"rojo": RED, "verde": GREEN, "azul": BLUE}
CHOICES = {"A": ["rojo", "azul"], "B": ["verde", "azul"], "C": ["verde"], "D": ["rojo", "verde", "azul"], "E": ["verde", "azul"], "F": ["azul"]}
CHAIN = {"WA": -6.1, "NT": -4.8, "Q": -3.5, "NSW": -2.2, "V": -0.9}


def box(x, y, name, color=INK, wide=0.95, tall=0.8, shift=0.16):
    return m.VGroup(m.RoundedRectangle(width=wide, height=tall, corner_radius=0.14, color=color, fill_color="#000000", fill_opacity=1, stroke_width=3).move_to([x, y, 0]), words(name, size=26).move_to([x, y + shift, 0])).set_z_index(2)


class Room(Piece):
    def construct(self):
        title = words("Si no hay ciclos, no hay que devolverse", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        links = m.VGroup(*[m.Line([*PLACES[a], 0], [*PLACES[b], 0], color=MUTED, stroke_width=3) for b, a in PARENT.items()])
        boxes = m.VGroup(*[box(x, y, name) for name, (x, y) in PLACES.items()])
        left = {name: list(shades) for name, shades in CHOICES.items()}
        dots = {}
        for name, shades in CHOICES.items():
            x, y = PLACES[name]
            for k, shade in enumerate(shades):
                dots[(name, shade)] = m.Dot([x + 0.27 * (k - (len(shades) - 1) / 2), y - 0.19, 0], radius=0.1, color=PAINT[shade]).set_z_index(4)
        rule = words("los que se tocan van de color distinto", size=28).move_to([3.8, 2.1, 0])
        self.play(m.FadeIn(title), m.FadeIn(links), m.FadeIn(boxes), *[m.FadeIn(dot) for dot in dots.values()], m.FadeIn(rule))
        self.wait(0.7)
        back = words("ida: de las hojas a la raíz", size=28, color=AMBER).move_to([3.8, 1.5, 0])
        self.play(m.FadeIn(back), run_time=0.6)
        for k, child in enumerate("FEDCB"):
            parent = PARENT[child]
            arrow = flight(bow(PLACES[child], PLACES[parent], 0.0, 0.58, 0.6), AMBER, 7, 0.22).set_z_index(3)
            lost = [shade for shade in left[parent] if all(shade == other for other in left[child])]
            text = f"{child} le quita {lost[0]} a {parent}" if lost else f"{child} no le quita nada a {parent}"
            row = words(text, size=28, color=RED if lost else MUTED).move_to([3.8, 1.02 - 0.42 * k, 0])
            self.play(m.FadeIn(arrow), m.FadeIn(row), run_time=0.5)
            for shade in lost:
                left[parent].remove(shade)
                self.play(m.FadeOut(dots.pop((parent, shade))), run_time=0.5)
            self.wait(0.45)
            self.play(m.FadeOut(arrow), run_time=0.2)
        forth = words("vuelta: de la raíz a las hojas, sin borrar nada", size=28, color=GREEN).move_to([3.8, -1.25, 0])
        self.play(m.FadeIn(forth), run_time=0.6)
        done = {}
        for name in "ABCDEF":
            done[name] = next(shade for shade in left[name] if done.get(PARENT.get(name)) != shade)
            x, y = PLACES[name]
            filled = m.VGroup(m.RoundedRectangle(width=0.95, height=0.8, corner_radius=0.14, color=INK, fill_color=PAINT[done[name]], fill_opacity=1, stroke_width=3).move_to([x, y, 0]), words(name, size=30).move_to([x, y, 0])).set_z_index(6)
            self.play(m.FadeIn(filled), run_time=0.4)
            self.wait(0.1)
        self.wait(0.6)
        cost = m.VGroup(words("con 30 variables y 3 colores:", size=28, color=MUTED).move_to([3.8, -1.9, 0]), tex(r"3^{30} \approx 2 \cdot 10^{14} \quad \text{contra} \quad 30 \cdot 3^2 = 270", size=32).move_to([3.8, -2.4, 0]))
        self.play(m.FadeIn(cost))
        self.wait(1)
        hub = (-3.5, -1.35)
        low = -2.5
        spokes = m.VGroup(*[m.Line([*hub, 0], [x, low, 0], color=MUTED, stroke_width=3) for x in CHAIN.values()])
        steps = list(CHAIN.values())
        road = m.VGroup(*[m.Line([a, low, 0], [b, low, 0], color=MUTED, stroke_width=3) for a, b in zip(steps, steps[1:])])
        towns = m.VGroup(*[box(x, low, name, wide=0.9, tall=0.55, shift=0) for name, x in CHAIN.items()])
        center = box(*hub, "SA", wide=0.9, tall=0.55, shift=0)
        self.play(m.FadeIn(spokes), m.FadeIn(road), m.FadeIn(towns), m.FadeIn(center))
        note = words("Australia tiene ciclos, pero todos pasan por SA", size=26, color=MUTED).move_to([-3.5, -3.1, 0])
        self.play(m.FadeIn(note))
        self.wait(1)
        fixed = m.VGroup(m.RoundedRectangle(width=0.9, height=0.55, corner_radius=0.14, color=INK, fill_color=RED, fill_opacity=1, stroke_width=3).move_to([*hub, 0]), words("SA", size=26).move_to([*hub, 0])).set_z_index(6)
        cut = words("se fija SA y lo que queda es un árbol", size=28, color=RED).move_to([3.8, -2.95, 0])
        self.play(m.FadeOut(spokes), m.FadeIn(fixed), m.FadeIn(cut))
        self.wait(1.5)
        end = words("Una pasada de ida y otra de vuelta resuelven el árbol", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
