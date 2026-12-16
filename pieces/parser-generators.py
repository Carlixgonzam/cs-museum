import manimgx as m
from style import Piece, tape, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

LEFT, SIDE = -5.9, 0.6
PARTS = [("12", 0, 2), ("+", 2, 3), ("7", 3, 4), ("+", 4, 5), ("305", 5, 8)]


def code(text, size=28, color=INK):
    body = text.replace("<", "}$<$\\texttt{").replace(">", "}$>$\\texttt{")
    return words("\\texttt{" + body + "}", size=size, color=color)


class Room(Piece):
    def construct(self):
        title = words("De letras sueltas a una cuenta", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        chars = tape("12+7+305", LEFT, 1.9, SIDE, 36)
        self.play(m.FadeIn(title), m.FadeIn(chars))
        lexer = m.VGroup(words("los tokens", size=28, color=BLUE).move_to([3.8, 2.15, 0]), code(r'TOKEN : \{ <NUM: (["0"-"9"])+> \}').move_to([3.8, 1.65, 0]))
        parser = m.VGroup(words("la gramática", size=28, color=GREEN).move_to([3.8, 0.75, 0]), code(r"void suma() : \{\}").move_to([3.8, 0.25, 0]), code(r'\{ <NUM> ( "+" <NUM> )* \}').move_to([3.8, -0.2, 0]))
        self.play(m.FadeIn(lexer))
        boxes = []
        for text, a, b in PARTS:
            color = BLUE if text != "+" else ORANGE
            middle = LEFT + SIDE * (a + b) / 2
            frame = m.Rectangle(width=SIDE * (b - a) - 0.06, height=SIDE - 0.06, color=color, stroke_width=5).move_to([middle, 1.9, 0]).set_z_index(4)
            name = code("NUM" if text != "+" else "+", 28, color).move_to([middle, 1.15, 0])
            boxes.append((middle, name, frame))
            self.play(m.FadeIn(frame), m.FadeIn(name), run_time=0.55)
        self.wait(0.5)
        self.play(m.FadeIn(parser))
        root = code("suma", 32, GREEN).move_to([LEFT + SIDE * 4, -1.2, 0])
        self.play(m.FadeIn(root))
        pointer = m.Triangle(color=AMBER, fill_color=AMBER, fill_opacity=1, stroke_width=0).scale(0.13).move_to([boxes[0][0], 0.75, 0])
        self.play(m.FadeIn(pointer), run_time=0.3)
        total, shown = 0, None
        for k, ((text, _, _), (middle, name, _)) in enumerate(zip(PARTS, boxes)):
            top, low = [middle, 0.55, 0], [LEFT + SIDE * 4 + (middle - LEFT - SIDE * 4) * 0.25, -0.95, 0]
            link = m.Line(top, low, color=MUTED, stroke_width=3)
            follow = boxes[k + 1][0] if k + 1 < len(boxes) else LEFT + SIDE * 8.6
            changes = []
            if text != "+":
                total += int(text)
                fresh = tex(f"= {total}", size=44, color=GREEN).move_to([LEFT + SIDE * 4 + 1.3, -1.2, 0])
                if shown:
                    changes.append(m.FadeOut(shown, run_time=0.2))
                changes.append(m.FadeIn(fresh))
                shown = fresh
            self.play(m.FadeIn(link), *changes, pointer.animate.move_to([follow, 0.75, 0]), run_time=0.75)
            self.wait(0.25)
        look = words("mira el token que sigue y decide:", size=28, color=AMBER).move_to([3.8, -1.05, 0])
        cases = m.VGroup(words("si es $+$, da otra vuelta", size=28, color=MUTED).move_to([3.8, -1.55, 0]), words("si no hay más, termina", size=28, color=MUTED).move_to([3.8, -2.0, 0]))
        self.play(m.FadeIn(look), m.FadeIn(cases))
        self.wait(0.6)
        actions = words("la cuenta se agrega con acciones en Java", size=28, color=GREEN).move_to([3.8, -2.75, 0])
        self.play(m.FadeIn(actions))
        self.wait(1.2)
        bad = tape("12++7", LEFT + 1.5 * SIDE, -2.3, SIDE, 36)
        self.play(m.FadeIn(bad))
        self.play(bad[3][1].animate.set_color(RED), m.FadeIn(m.Square(side_length=SIDE - 0.06, color=RED, stroke_width=5).move_to([LEFT + SIDE * 5, -2.3, 0]).set_z_index(4)))
        fault = words("error: después de $+$ esperaba un número", size=28, color=RED).move_to([LEFT + SIDE * 4, -3.0, 0])
        self.play(m.FadeIn(fault))
        self.wait(1.2)
        end = words("Se escribe la gramática, y JavaCC escribe el programa", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
