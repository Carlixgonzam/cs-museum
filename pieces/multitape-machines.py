import manimgx as m
from style import Piece, tape, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

LEFT, SIDE, SIZE = -6.1, 0.58, 4


def single(n):
    belt = list("a" * n + "b" * n + " ")
    state, place, log = "pick", 0, []
    table = {("pick", "a"): ("X", 1, "seek"), ("pick", "Y"): ("Y", 1, "check"), ("seek", "a"): ("a", 1, "seek"), ("seek", "Y"): ("Y", 1, "seek"), ("seek", "b"): ("Y", -1, "back"),
             ("back", "a"): ("a", -1, "back"), ("back", "Y"): ("Y", -1, "back"), ("back", "X"): ("X", 1, "pick"), ("check", "Y"): ("Y", 1, "check"), ("check", " "): (" ", 0, "done")}
    while state != "done":
        write, move, state = table[(state, belt[place])]
        log.append((place, write if write != belt[place] else None, place + move))
        belt[place] = write
        place += move
    return log


def double(n):
    belt, top, low, log = "a" * n + "b" * n + " ", 0, 1, []
    while belt[top] == "a":
        log.append((low, top + 1, low + 1))
        top, low = top + 1, low + 1
    low -= 1
    log.append((None, top, low))
    while belt[top] == "b":
        top, low = top + 1, low - 1
        log.append((None, top, low))
    log.append((None, top, low))
    return log


def head(k, y, color):
    return m.Triangle(color=color, fill_color=color, fill_opacity=1, stroke_width=0).scale(0.13).move_to([LEFT + SIDE * (k + 0.5), y - 0.45, 0])


class Room(Piece):
    def construct(self):
        title = words("La misma pregunta con dos cintas y con una", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        task = words("¿hay tantas $a$ como $b$ en $a^4 b^4$?", size=30).move_to([3.8, 2.1, 0])
        names = m.VGroup(words("dos cintas", size=28, color=BLUE).move_to([-3.5, 2.3, 0]), words("una cinta", size=28, color=ORANGE).move_to([-3.5, -0.6, 0]))
        word = "a" * SIZE + "b" * SIZE + " "
        first, second = tape(word, LEFT, 1.65, SIDE, 34), tape(" " * 9, LEFT, 0.55, SIDE, 34)
        self.play(m.FadeIn(title), m.FadeIn(task), m.FadeIn(names[0]), m.FadeIn(first), m.FadeIn(second))
        top, low = head(0, 1.65, BLUE), head(1, 0.55, BLUE)
        self.play(m.FadeIn(top), m.FadeIn(low), run_time=0.4)
        shown = {}

        def tally(name, steps, color, y):
            fresh = m.VGroup(words(name, size=30, color=color).move_to([2.9, y, 0]), tex(str(steps), size=44, color=color).move_to([4.7, y, 0]), words("pasos", size=30, color=color).move_to([5.8, y, 0]))
            if name in shown:
                self.remove(shown[name])
            self.add(fresh)
            shown[name] = fresh

        for k, (write, over, under) in enumerate(double(SIZE)):
            moves = [top.animate.move_to(head(over, 1.65, BLUE).get_center()), low.animate.move_to(head(under, 0.55, BLUE).get_center())]
            if write is not None:
                moves.append(m.FadeIn(tex("a", size=34, color=BLUE).move_to([LEFT + SIDE * (write + 0.5), 0.55, 0])))
            tally("dos cintas", k + 1, BLUE, 1.3)
            self.play(*moves, run_time=0.42)
        self.wait(0.6)
        cells = tape(word, LEFT, -1.3, SIDE, 34)
        walker = head(0, -1.3, ORANGE)
        self.play(m.FadeIn(names[1]), m.FadeIn(cells), m.FadeIn(walker))
        marks = [cell[1] for cell in cells]
        for k, (place, write, follow) in enumerate(single(SIZE)):
            if write:
                fresh = tex(write, size=34, color=AMBER).move_to([LEFT + SIDE * (place + 0.5), -1.3, 0])
                self.remove(marks[place])
                cells[place].remove(marks[place])
                self.add(fresh)
                marks[place] = fresh
            tally("una cinta", k + 1, ORANGE, 0.75)
            self.play(walker.animate.move_to(head(follow, -1.3, ORANGE).get_center()), run_time=0.16)
        back = words("tacha una $a$, busca una $b$ y vuelve", size=28, color=ORANGE).move_to([-3.5, -2.35, 0])
        self.play(m.FadeIn(back))
        self.wait(0.6)
        columns = (2.0, 3.9, 5.8)
        table = m.VGroup(m.VGroup(tex("n", size=34, color=MUTED).move_to([columns[0], -0.1, 0]), words("dos cintas", size=26, color=BLUE).move_to([columns[1], -0.1, 0]), words("una cinta", size=26, color=ORANGE).move_to([columns[2], -0.1, 0])))
        for k, n in enumerate((4, 8, 16)):
            y = -0.6 - 0.5 * k
            table.add(m.VGroup(*[tex(str(value), size=36, color=color).move_to([x, y, 0]) for x, value, color in zip(columns, (n, len(double(n)), len(single(n))), (INK, BLUE, ORANGE))]))
        self.play(m.LaggedStart(*[m.FadeIn(row) for row in table], lag_ratio=0.3), run_time=1.4)
        law = m.VGroup(words("una cinta puede imitar a varias:", size=28, color=GREEN).move_to([3.8, -2.35, 0]), words("$n$ pasos se vuelven del orden de $n^2$", size=28, color=GREEN).move_to([3.8, -2.85, 0]))
        self.play(m.FadeIn(law))
        self.wait(1.3)
        end = words("Más cintas ahorran pasos, pero no resuelven más problemas", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
