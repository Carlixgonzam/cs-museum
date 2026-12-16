import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, INK

COUNT, SIDE, LEFT = 16, 0.38, -6.35
HIGH, NEXT, FLOOR, UNIT = 2.0, 1.2, -2.65, 0.3


class Room(Piece):
    def construct(self):
        title = words("Un arreglo que crece cuando se llena", size=36, color=MUTED).to_edge(m.UP, buff=0.5)

        def x(k):
            return LEFT + SIDE * k

        def row(size, y):
            return m.VGroup(*[m.Square(side_length=SIDE, color=MUTED, stroke_width=2.5).move_to([x(k), y, 0]) for k in range(size)])

        def unit(k, level, color):
            return m.Square(side_length=0.26, color=color, fill_color=color, fill_opacity=0.75, stroke_width=0).move_to([x(k), FLOOR + UNIT * (level + 0.5), 0])

        base = m.Line([x(0) - 0.25, FLOOR - 0.02, 0], [x(COUNT - 1) + 0.25, FLOOR - 0.02, 0], color=MUTED, stroke_width=2)
        name = words("lo que costó cada inserción", size=24, color=MUTED).move_to([-3.5, FLOOR - 0.35, 0])
        notes = m.VGroup(
            words("si hay espacio, se guarda y ya", size=28, color=GREEN).move_to([3.8, 2.0, 0]),
            words("si no, se pide el doble de espacio", size=28, color=ORANGE).move_to([3.8, 1.3, 0]),
            words("y se copia todo lo que había", size=28, color=ORANGE).move_to([3.8, 0.8, 0]),
        )
        cells, size = row(1, HIGH), 1
        self.play(m.FadeIn(title), m.FadeIn(cells), m.FadeIn(base), m.FadeIn(name), m.FadeIn(notes[0]))
        items, units, shown = [], [], False
        for k in range(COUNT):
            pace = 0.4 if k < 5 else 0.2
            copies = 0
            if k == size:
                copies = size
                size *= 2
                fresh = row(size, NEXT)
                moves = [m.FadeIn(fresh)]
                if not shown:
                    moves += [m.FadeIn(notes[1]), m.FadeIn(notes[2])]
                    shown = True
                self.play(*moves, run_time=0.4)
                pile = [unit(k, level, ORANGE) for level in range(copies)]
                self.play(m.LaggedStart(*[item.animate.shift([0, NEXT - HIGH, 0]) for item in items], lag_ratio=0.25),
                          m.LaggedStart(*[m.FadeIn(one) for one in pile], lag_ratio=0.25), run_time=0.6 + 0.08 * copies)
                units += pile
                self.play(m.FadeOut(cells), run_time=0.25)
                cells = fresh
                self.play(*[part.animate.shift([0, HIGH - NEXT, 0]) for part in (cells, *items)], run_time=0.35)
            item = tex(str(k + 1), size=24).move_to([x(k), HIGH, 0]).set_z_index(3)
            units.append(unit(k, copies, GREEN))
            items.append(item)
            self.play(m.FadeIn(item), m.FadeIn(units[-1]), run_time=pace)
        total = len(units)
        count = m.VGroup(
            words(f"16 inserciones, {total} pasos en total:", size=28).move_to([3.8, -0.1, 0]),
            words(f"{total - COUNT} fueron copias", size=28, color=ORANGE).move_to([3.8, -0.6, 0]),
        )
        self.play(m.FadeIn(count))
        self.wait(0.8)
        share = words("repartidos, no llegan a 2 por inserción", size=28, color=AMBER).move_to([3.8, -1.3, 0])
        spots = [[x(k), FLOOR + UNIT * (level + 0.5), 0] for level in range(2) for k in range(COUNT)]
        kept = [one for one in units if one.get_center()[1] < FLOOR + 2 * UNIT]
        used = {(round(one.get_center()[0], 2), round(one.get_center()[1], 2)) for one in kept}
        free = [spot for spot in spots if (round(spot[0], 2), round(spot[1], 2)) not in used]
        loose = [one for one in units if one not in kept]
        even = words("los mismos 31 pasos, repartidos", size=24, color=AMBER).move_to(name.get_center())
        self.play(m.FadeIn(share), m.FadeOut(name), m.FadeIn(even), *[one.animate.move_to(spot) for one, spot in zip(loose, free)], run_time=1.6)
        self.wait(0.7)
        law = m.VGroup(
            words("una puede costar $O(n)$, pero", size=28).move_to([3.8, -2.1, 0]),
            words("$n$ seguidas cuestan $O(n)$ entre todas", size=28).move_to([3.8, -2.6, 0]),
        )
        self.play(m.FadeIn(law))
        self.wait(1.5)
        end = words("La copia es cara, pero se paga cada vez menos seguido", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
