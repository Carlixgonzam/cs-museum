import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, INK

TEXT = ["el", "perro", "y", "el", "gato", "y", "el", "loro"]
TOP, STEP = 0.55, 0.62
KEY, VALUE = -4.5, -2.4


def lettering(word, size, x, y):
    one, low, tall = words(word, size=size), words("y", size=size), words("x", size=size)
    tail = low.height - tall.height if set(word) & set("gpqy") else 0
    return one.move_to([x, y - tall.height / 2 - tail + one.height / 2, 0])


class Room(Piece):
    def construct(self):
        title = words("Contar las palabras de una frase", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        spoken, x = [], -6.5
        for word in TEXT:
            one = lettering(word, 36, 0, 1.95)
            one.shift([x + one.width / 2, 0, 0])
            x += one.width + 0.24
            spoken.append(one)
        shift = -3.5 - (spoken[0].get_left()[0] + spoken[-1].get_right()[0]) / 2
        for one in spoken:
            one.shift([shift, 0, 0])
        heads = [words("llave", size=26, color=BLUE).move_to([KEY, 1.15, 0]), words("valor", size=26, color=AMBER).move_to([VALUE, 1.15, 0])]
        self.play(m.FadeIn(title), *[m.FadeIn(part) for part in (*spoken, *heads)])
        rules = [
            m.VGroup(words("llave nueva: se abre una fila", size=28, color=BLUE).move_to([3.8, 2.0, 0])),
            m.VGroup(words("llave conocida: se cambia su valor,", size=28, color=AMBER).move_to([3.8, 1.3, 0]), words("no se repite la fila", size=28, color=AMBER).move_to([3.8, 0.85, 0])),
        ]
        table, told = {}, set()
        for word, one in zip(TEXT, spoken):
            known = word in table
            color = AMBER if known else BLUE
            bar = m.Line([one.get_left()[0], 1.62, 0], [one.get_right()[0], 1.62, 0], color=color, stroke_width=6)
            moves = [m.FadeIn(bar)]
            if known not in told:
                told.add(known)
                moves.append(m.FadeIn(rules[known]))
            self.play(*moves, run_time=0.35)
            if known:
                row, number, frame, count = table[word]
                fresh = tex(str(count + 1), size=38, color=AMBER).move_to(number.get_center())
                self.play(frame.animate.set_stroke(AMBER, width=5), m.FadeOut(number), m.FadeIn(fresh), run_time=0.45)
                self.play(frame.animate.set_stroke(MUTED, width=2.5), m.FadeOut(bar), run_time=0.25)
                table[word] = (row, fresh, frame, count + 1)
            else:
                y = TOP - STEP * len(table)
                frame = m.Rectangle(width=4.2, height=0.54, color=MUTED, stroke_width=2.5).move_to([-3.45, y, 0])
                row = lettering(word, 36, KEY, y - 0.02)
                number = tex("1", size=38, color=AMBER).move_to([VALUE, y, 0])
                self.play(m.FadeIn(frame), one.copy().animate.move_to(row.get_center()), m.FadeIn(number), run_time=0.5)
                self.play(m.FadeOut(bar), run_time=0.15)
                table[word] = (row, number, frame, 1)
        assert {word: part[3] for word, part in table.items()} == {"el": 3, "perro": 1, "y": 2, "gato": 1, "loro": 1}
        self.wait(0.3)
        ask = words("buscar(y) devuelve 2", size=30, color=GREEN).move_to([3.8, 0.1, 0])
        self.play(m.FadeIn(ask), table["y"][2].animate.set_stroke(GREEN, width=6))
        self.wait(0.7)
        costs = [("lista sin orden", "O(n)", MUTED), ("arreglo ordenado", r"O(\log n)", BLUE), ("tabla de hash", "O(1)", GREEN)]
        head = words("¿cuánto cuesta buscar?", size=28).move_to([3.8, -0.75, 0])
        self.play(m.FadeIn(head), run_time=0.4)
        for k, (name, cost, color) in enumerate(costs):
            y = -1.25 - 0.48 * k
            self.play(m.FadeIn(words(name, size=28, color=color).move_to([3.0, y, 0])), m.FadeIn(tex(cost, size=34, color=color).move_to([5.4, y, 0])), run_time=0.4)
        hint = words("(la de hash, en promedio)", size=26, color=MUTED).move_to([3.8, -2.75, 0])
        self.play(m.FadeIn(hint), run_time=0.4)
        self.wait(1.4)
        end = words("Se pregunta por el nombre, no por la posición", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
