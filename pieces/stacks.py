import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, RED, INK

PAIRS = {")": "(", "]": "[", "}": "{"}
COLORS = {"(": BLUE, "[": AMBER, "{": GREEN}
FIRST = "{a[(b+c)d]}"
SECOND = "[(a+b]c)"
FLOOR = -2.75


def glyph(mark):
    return {"{": r"\{", "}": r"\}"}.get(mark, mark)


class Room(Piece):
    def construct(self):
        title = words("¿Cierran bien los paréntesis?", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        well = m.VMobject(color=MUTED, stroke_width=4).set_points_as_corners([[-4.4, 0.35, 0], [-4.4, FLOOR, 0], [-2.6, FLOOR, 0], [-2.6, 0.35, 0]])
        name = words("pila", size=28, color=MUTED).move_to([-5.1, -2.5, 0])
        rules = m.VGroup(
            words("si abre, se apila", size=30).move_to([3.8, 2.1, 0]),
            words("si cierra, se saca el de arriba", size=30).move_to([3.8, 1.55, 0]),
            words("y tiene que ser su pareja", size=30).move_to([3.8, 1.0, 0]),
        )
        self.play(m.FadeIn(title), m.FadeIn(well), m.FadeIn(name), m.FadeIn(rules))
        self.wait(0.5)

        def read(text, pace):
            gap = 0.5
            signs = [tex(glyph(mark), size=52, color=DIM).move_to([-3.5 + gap * (k - (len(text) - 1) / 2), 1.75, 0]) for k, mark in enumerate(text)]
            finger = m.Triangle(color=INK, fill_color=INK, fill_opacity=1, stroke_width=0).scale(0.11).move_to([signs[0].get_center()[0], 1.2, 0])
            self.play(*[m.FadeIn(sign) for sign in signs], m.FadeIn(finger), run_time=0.6)
            stack = []
            for k, mark in enumerate(text):
                x = signs[k].get_center()[0]
                self.play(finger.animate.move_to([x, 1.2, 0]), run_time=pace * 0.6)
                if mark in COLORS:
                    signs[k].set_color(COLORS[mark])
                    plate = m.VGroup(m.Rectangle(width=1.6, height=0.6, color=COLORS[mark], fill_color=COLORS[mark], fill_opacity=0.3, stroke_width=3), tex(glyph(mark), size=40))
                    plate.move_to([x, 1.75, 0])
                    self.play(plate.animate.move_to([-3.5, FLOOR + 0.4 + 0.7 * len(stack), 0]), run_time=pace)
                    stack.append((mark, plate))
                elif mark in PAIRS:
                    top, plate = stack.pop()
                    if top != PAIRS[mark]:
                        signs[k].set_color(RED)
                        self.play(plate[0].animate.set_color(RED), run_time=0.5)
                        stack.append((top, plate))
                        return signs, finger, stack, False
                    signs[k].set_color(COLORS[top])
                    self.play(m.FadeOut(plate, shift=[0.9, 0.25, 0]), run_time=pace)
                else:
                    signs[k].set_color(MUTED)
            return signs, finger, stack, not stack

        signs, finger, _, _ = read(FIRST, 0.55)
        good = words("se acabó el texto y la pila quedó vacía: sí", size=28, color=GREEN).move_to([3.8, 0.1, 0])
        self.play(m.FadeIn(good))
        self.wait(0.9)
        self.play(*[m.FadeOut(sign) for sign in signs], m.FadeOut(finger), run_time=0.4)
        read(SECOND, 0.5)
        bad = m.VGroup(words("llega ] y arriba hay un (, así que no", size=28, color=RED).move_to([3.8, -0.6, 0]))
        self.play(m.FadeIn(bad))
        self.wait(0.8)
        cost = m.VGroup(
            words("solo se toca el de arriba,", size=28).move_to([3.8, -1.55, 0]),
            words("así que apilar y sacar cuestan $O(1)$", size=28).move_to([3.8, -2.05, 0]),
            words("revisar $n$ símbolos cuesta $O(n)$", size=28, color=AMBER).move_to([3.8, -2.65, 0]),
        )
        self.play(m.FadeIn(cost))
        self.wait(1.4)
        end = words("El último que abrió es el primero que tiene que cerrar", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
