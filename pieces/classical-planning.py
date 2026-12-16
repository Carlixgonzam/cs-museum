import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

FLOOR, SIDE = -2.1, 0.95
COLUMNS = {"left": -5.6, "middle": -3.6, "right": -1.6}
SHADES = {"A": ORANGE, "B": BLUE, "C": GREEN}


def over(a, b):
    return rf"\text{{Sobre}}({a}, {b if len(b) == 1 else chr(92) + 'text{' + b + '}'})"


def clear(a):
    return rf"\text{{Despejar}}({a})"


class Room(Piece):
    def construct(self):
        title = words("Tres bloques y un plan", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        goal = m.VGroup(words("objetivo:", size=28, color=AMBER), tex(over("A", "B") + r" \land " + over("B", "C"), size=32, color=AMBER)).arrange(m.RIGHT, buff=0.25).move_to([-3.6, 2.2, 0])
        table = m.Line([-6.6, FLOOR, 0], [-0.6, FLOOR, 0], color=MUTED, stroke_width=6)
        blocks = {name: m.VGroup(m.Square(side_length=SIDE * 0.96, color=shade, fill_color=shade, fill_opacity=0.45, stroke_width=4), tex(name, size=44)) for name, shade in SHADES.items()}

        def seat(column, level):
            return [COLUMNS[column], FLOOR + SIDE * (level + 0.5) + 0.03, 0]

        blocks["B"].move_to(seat("left", 0))
        blocks["A"].move_to(seat("middle", 0))
        blocks["C"].move_to(seat("middle", 1))
        self.play(m.FadeIn(title), m.FadeIn(table), *[m.FadeIn(block) for block in blocks.values()], m.FadeIn(goal))
        head = words("el estado es una lista de hechos", size=28, color=MUTED).move_to([3.8, -0.65, 0])
        slots = {over("A", "Tablero"): (2.3, 0), over("B", "Tablero"): (2.3, 1), over("C", "A"): (2.3, 2), clear("B"): (5.4, 1), clear("C"): (5.4, 2)}

        def fact(text, x, row, color=INK):
            body = tex(text, size=34, color=color)
            return body.move_to([x - 1.35 + body.width / 2, -1.25 - 0.55 * row, 0])

        facts = {text: fact(text, *place) for text, place in slots.items()}
        self.play(m.FadeIn(head), m.LaggedStart(*[m.FadeIn(entry) for entry in facts.values()], lag_ratio=0.2), run_time=1.5)
        self.wait(0.6)
        card = None

        def show(name, needs, gains, losses):
            nonlocal card
            rows = [tex(name, size=38, color=AMBER).move_to([3.8, 2.15, 0])]
            lines = [("pide", r" \land ".join(needs[:2]), 1.55, INK), ("agrega", r" \land ".join(gains), 0.65, GREEN), ("borra", r" \land ".join(losses), 0.2, RED)]
            lines += [("", r"\land " + needs[2], 1.13, INK)] if len(needs) > 2 else []
            for label, text, y, color in lines:
                body = tex(text, size=30, color=color)
                rows.append(body.move_to([1.95 + body.width / 2, y, 0]))
                if label:
                    rows.append(words(label, size=28, color=MUTED).move_to([1.2, y, 0]))
            fresh = m.VGroup(*rows)
            if card:
                self.play(m.FadeOut(card), run_time=0.3)
            self.play(m.FadeIn(fresh), run_time=0.6)
            card = fresh

        shake = words("A no se puede mover: tiene a C encima", size=28, color=RED).move_to([3.8, 1.5, 0])
        self.play(m.FadeIn(shake), blocks["A"][0].animate.set_color(RED), run_time=0.6)
        self.wait(0.9)
        self.play(m.FadeOut(shake), blocks["A"][0].animate.set_color(ORANGE), run_time=0.4)
        steps = [("C", ("right", 0), r"\text{MoverSobreTablero}(C, A)", [over("C", "A"), clear("C")], [(over("C", "Tablero"), (2.3, 2)), (clear("A"), (5.4, 0))], [over("C", "A")]),
                 ("B", ("right", 1), r"\text{Mover}(B, \text{Tablero}, C)", [over("B", "Tablero"), clear("B"), clear("C")], [(over("B", "C"), (2.3, 1))], [over("B", "Tablero"), clear("C")]),
                 ("A", ("right", 2), r"\text{Mover}(A, \text{Tablero}, B)", [over("A", "Tablero"), clear("A"), clear("B")], [(over("A", "B"), (2.3, 0))], [over("A", "Tablero"), clear("B")])]
        for name, place, label, needs, gains, losses in steps:
            show(label, needs, [text for text, _ in gains], losses)
            self.play(*[facts[text].animate.set_color(AMBER) for text in needs], run_time=0.4)
            self.wait(0.6)
            block, target = blocks[name], seat(*place)
            lift = 1.45
            self.play(block.animate.move_to([block.get_center()[0], lift, 0]), *[facts[text].animate.set_color(RED) for text in losses], run_time=0.5)
            self.play(block.animate.move_to([target[0], lift, 0]), *[m.FadeOut(facts.pop(text)) for text in losses], run_time=0.5)
            fresh = {text: fact(text, *spot, GREEN) for text, spot in gains}
            self.play(block.animate.move_to(target), *[m.FadeIn(entry) for entry in fresh.values()], run_time=0.5)
            facts.update(fresh)
            self.wait(0.4)
            self.play(*[entry.animate.set_color(INK) for entry in facts.values()], run_time=0.3)
        done = [facts[over("A", "B")], facts[over("B", "C")]]
        self.play(*[entry.animate.set_color(GREEN) for entry in done], goal.animate.set_color(GREEN))
        count = words("objetivo cumplido en tres acciones", size=28, color=GREEN).move_to([-3.6, -2.75, 0])
        self.play(m.FadeIn(count))
        self.wait(1.3)
        end = words("Un plan es una cadena de hechos que se borran y se agregan", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
