import manimgx as m
from style import Piece, tape, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

WORD = "aabb"
STACK, BASE = -3.5, -2.7
LEFT, SIDE = -3.5 - 0.62 * 2, 0.62
STEPS = ["open", "read", "open", "read", "close", "read", "read"]


def plate(k, letter):
    spot = [STACK, BASE + 0.29 + 0.54 * k, 0]
    color = AMBER if letter == "S" else BLUE
    return m.VGroup(m.Rectangle(width=1.1, height=0.48, color=color, fill_color=color, fill_opacity=0.45, stroke_width=2).move_to(spot), tex(letter, size=34).move_to(spot))


class Room(Piece):
    def construct(self):
        title = words("Derivar con una pila", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        rules = m.VGroup(tex(r"S \to aSb", size=44).move_to([2.7, 2.1, 0]), tex(r"S \to \lambda", size=44).move_to([5.1, 2.1, 0]))
        cells = tape(WORD, LEFT, 2.0, SIDE)
        pointer = m.Triangle(color=AMBER, fill_color=AMBER, fill_opacity=1, stroke_width=0).scale(0.13).move_to([LEFT + SIDE / 2, 1.52, 0])
        walls = m.VMobject(color=MUTED, stroke_width=4).set_points_as_corners([[STACK - 0.66, BASE + 2.5, 0], [STACK - 0.66, BASE, 0], [STACK + 0.66, BASE, 0], [STACK + 0.66, BASE + 2.5, 0]])
        label = words("pila", size=28, color=MUTED).move_to([STACK + 1.2, BASE + 0.25, 0])
        self.play(m.FadeIn(title), m.FadeIn(rules), m.FadeIn(cells), m.FadeIn(pointer), m.FadeIn(walls), m.FadeIn(label))
        head = m.VGroup(words("leído", size=28, color=MUTED).move_to([2.3, 1.3, 0]), words("pila, desde arriba", size=28, color=MUTED).move_to([4.9, 1.3, 0]))
        self.play(m.FadeIn(head))
        content, plates, done = ["S"], [plate(0, "S")], 0

        def record(k):
            y = 0.75 - 0.46 * k
            row = [tex(WORD[:done] or r"\lambda", size=36, color=GREEN).move_to([2.3, y, 0])]
            top = m.VGroup(*[tex(letter, size=36, color=AMBER if letter == "S" else BLUE) for letter in reversed(content)]) if content else m.VGroup(tex(r"\lambda", size=36, color=MUTED))
            row.append(top.arrange(m.RIGHT, buff=0.1, aligned_edge=m.DOWN).move_to([4.9, y, 0]))
            return m.FadeIn(m.VGroup(*row))

        self.play(m.FadeIn(plates[0]), record(0))
        self.wait(0.5)
        note, frame = None, None
        for k, step in enumerate(STEPS):
            text, color = {"open": ("arriba hay $S$: la cambia por $aSb$", AMBER), "close": ("arriba hay $S$: la cambia por $\\lambda$", AMBER), "read": (f"arriba hay ${content[-1]}$ y se lee ${content[-1]}$: coinciden", BLUE)}[step]
            fresh = words(text, size=28, color=color).move_to([-3.5, 0.65, 0])
            if note:
                self.remove(note)
            self.add(fresh)
            note = fresh
            moves = [m.FadeOut(plates.pop())]
            content.pop()
            if step == "open":
                for letter in "bSa":
                    plates.append(plate(len(content), letter))
                    content.append(letter)
                    moves.append(m.FadeIn(plates[-1]))
            if step == "read":
                moves += [cells[done][1].animate.set_color(GREEN), pointer.animate.move_to([LEFT + SIDE * (done + 1.5), 1.52, 0])]
                done += 1
            else:
                rule = rules[0 if step == "open" else 1]
                box = m.Rectangle(width=2.0, height=0.62, color=AMBER, stroke_width=3).move_to(rule.get_center())
                moves.append(m.FadeIn(box))
            self.play(*moves, record(k + 1), run_time=0.8)
            self.wait(0.75 if k < 2 else 0.5)
            if step != "read":
                self.play(m.FadeOut(box), run_time=0.2)
        self.remove(note)
        good = words("se acabaron la palabra y la pila: se acepta", size=28, color=GREEN).move_to([-3.5, 0.65, 0])
        self.play(m.FadeIn(good))
        self.wait(0.6)
        chain = tex(r"S \Rightarrow aSb \Rightarrow aaSbb \Rightarrow aabb", size=38).move_to([3.8, -3.1, 0])
        self.play(m.FadeIn(chain))
        self.wait(1.4)
        end = words("Lo leído y lo que queda en la pila forman la derivación", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
