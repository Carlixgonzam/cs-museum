import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

CENTERS = {"A": -5.05, "B": -2.05}
SIDE, LEVEL = 2.8, 0.55
CRUMBS = [(-0.7, -0.75), (-0.25, -0.95), (0.3, -0.72), (0.72, -0.98), (0.05, -0.6)]
RULES = [("A", "sucio", "aspirar"), ("A", "limpio", "ir a la derecha"), ("B", "sucio", "aspirar"), ("B", "limpio", "ir a la izquierda")]


class Room(Piece):
    def construct(self):
        title = words("Una aspiradora que decide sola", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        rooms = m.VGroup(*[m.Square(side_length=SIDE, color=MUTED, stroke_width=4).move_to([x, LEVEL, 0]) for x in CENTERS.values()])
        names = m.VGroup(*[tex(name, size=40, color=MUTED).move_to([x - 1.1, LEVEL + 1.1, 0]) for name, x in CENTERS.items()])
        dirt = {name: m.VGroup(*[m.Dot([x + dx, LEVEL + dy, 0], radius=0.11, color=ORANGE) for dx, dy in CRUMBS]) for name, x in CENTERS.items()}
        robot = m.VGroup(m.Circle(radius=0.5, color=BLUE, fill_color=BLUE, fill_opacity=0.45, stroke_width=5), m.Dot(radius=0.12, color=INK)).move_to([CENTERS["A"], LEVEL + 0.25, 0]).set_z_index(3)
        self.play(m.FadeIn(title), m.FadeIn(rooms), m.FadeIn(names), *[m.FadeIn(heap) for heap in dirt.values()], m.FadeIn(robot))
        head = m.VGroup(words("percibe", size=28, color=MUTED).move_to([2.4, 2.1, 0]), words("y entonces", size=28, color=MUTED).move_to([5.3, 2.1, 0]))
        rows = {}
        for k, (place, state, action) in enumerate(RULES):
            y = 1.55 - 0.48 * k
            rows[(place, state)] = m.VGroup(words(f"[{place}, {state}]", size=30).move_to([2.4, y, 0]), words(action, size=30).move_to([5.3, y, 0]))
        self.play(m.FadeIn(head), m.LaggedStart(*[m.FadeIn(row) for row in rows.values()], lag_ratio=0.25), run_time=1.4)
        self.wait(0.5)
        score = words("un punto por cada cuarto limpio, en cada paso", size=28, color=GREEN).move_to([3.8, -0.6, 0])
        self.play(m.FadeIn(score))
        shown = {}

        def board(name, text, y, color):
            fresh = words(text, size=32, color=color).move_to([-3.55, y, 0])
            if name in shown:
                self.remove(shown[name])
            self.add(fresh)
            shown[name] = fresh

        place, dirty, points, moves = "A", {"A", "B"}, 0, 0
        board("points", "puntos: 0", -1.35, GREEN)
        for step in range(8):
            state = "sucio" if place in dirty else "limpio"
            row = rows[(place, state)]
            row.set_color(AMBER)
            pace = 0.65 if step < 4 else 0.4
            if state == "sucio":
                self.play(robot.animate.move_to([CENTERS[place], LEVEL - 0.75, 0]), m.FadeOut(dirt[place]), run_time=pace)
                dirty.discard(place)
                self.play(robot.animate.move_to([CENTERS[place], LEVEL + 0.25, 0]), run_time=pace * 0.6)
            else:
                place, moves = "B" if place == "A" else "A", moves + 1
                self.play(robot.animate.move_to([CENTERS[place], LEVEL + 0.25, 0]), run_time=pace)
            points += 2 - len(dirty)
            board("points", f"paso {step + 1}, puntos: {points}", -1.35, GREEN)
            self.wait(0.25)
            row.set_color(INK)
        self.wait(0.4)
        price = words("¿y si moverse costara un punto?", size=28, color=RED).move_to([3.8, -1.2, 0])
        self.play(m.FadeIn(price))
        board("cost", f"menos {moves} movimientos: {points - moves}", -1.9, RED)
        self.wait(0.9)
        better = words(f"la que limpia y se queda quieta: {points} $-$ 1 = {points - 1}", size=28, color=AMBER).move_to([3.8, -1.75, 0])
        self.play(m.FadeIn(better))
        self.wait(0.8)
        law = m.VGroup(words("racional: hace lo que espera que le dé más,", size=28).move_to([3.8, -2.45, 0]), words("según lo que ha percibido", size=28).move_to([3.8, -2.9, 0]))
        self.play(m.FadeIn(law))
        self.wait(1.3)
        end = words("Ser racional depende de cómo se cuenten los puntos", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
