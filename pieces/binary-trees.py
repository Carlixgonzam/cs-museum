import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, INK

HUB, WIDE, TOP, DROP = -3.5, 6.2, 2.1, 0.78
SHADES = [AMBER, GREEN, BLUE, ORANGE]


class Room(Piece):
    def construct(self):
        title = words("A lo sumo dos hijos por nodo", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        self.play(m.FadeIn(title))

        def spot(level, k):
            return [HUB - WIDE / 2 + WIDE * (2 * k + 1) / 2 ** (level + 1), TOP - DROP * level, 0]

        def ball(where, color, radius=0.21):
            return m.Circle(radius=radius, color=color, fill_color="#000000", fill_opacity=1, stroke_width=4).move_to(where).set_z_index(2)

        total = 0
        lines, balls = [], []
        head = words("cada nivel tiene el doble que el anterior", size=28).move_to([3.8, 2.1, 0])
        for level in range(4):
            ties = [m.Line(spot(level - 1, k // 2), spot(level, k), color=MUTED, stroke_width=3) for k in range(2 ** level)] if level else []
            row = [ball(spot(level, k), SHADES[level]) for k in range(2 ** level)]
            total += 2 ** level
            count = m.VGroup(words(f"nivel {level}:", size=28, color=SHADES[level]).move_to([2.9, 1.55 - 0.45 * level, 0]), tex(str(2 ** level), size=34, color=SHADES[level]).move_to([4.1, 1.55 - 0.45 * level, 0]))
            moves = [m.FadeIn(part) for part in (*ties, *row)] + [m.FadeIn(count)]
            if level == 1:
                moves.append(m.FadeIn(head))
            self.play(*moves, run_time=0.6)
            self.wait(0.4)
            lines += ties
            balls += row
        assert total == 15
        full = tex(r"1 + 2 + 4 + 8 = 15 = 2^4 - 1", size=36).move_to([3.8, -0.35, 0])
        self.play(m.FadeIn(full))
        rule = tex(r"h + 1 \le n \le 2^{h+1} - 1", size=42, color=AMBER).move_to([3.8, -1.05, 0])
        self.play(m.FadeIn(rule))
        self.wait(1)
        thin = m.VGroup(words("pero también puede salir muy flaco", size=28, color=ORANGE).move_to([3.8, -1.75, 0]))
        path = [(0, 0)]
        for level in range(1, 4):
            path.append((level, 2 * path[-1][1] + 1))
        keep = {2 ** level - 1 + k for level, k in path}
        moves = [m.FadeIn(thin)]
        for j, one in enumerate(balls):
            if j not in keep:
                moves.append(one.animate.set_stroke(DIM, width=2))
            else:
                moves.append(one.animate.set_stroke(ORANGE, width=6))
        for j, line in enumerate(lines, start=1):
            moves.append(line.animate.set_stroke(ORANGE if j in keep else DIM, width=6 if j in keep else 2))
        self.play(*moves, run_time=0.8)
        same = words("4 nodos con la misma altura, 3", size=28, color=ORANGE).move_to([-3.5, -0.95, 0])
        self.play(m.FadeIn(same))
        self.wait(1)
        assert 2 ** 19 - 1 < 10 ** 6 <= 2 ** 20 - 1
        bars = words("altura con un millón de nodos", size=26, color=MUTED).move_to([-3.5, -1.65, 0])
        small = m.Rectangle(width=0.05, height=0.3, color=GREEN, fill_color=GREEN, fill_opacity=1, stroke_width=0).move_to([-6.375, -2.15, 0])
        big = m.Rectangle(width=5.8, height=0.3, color=ORANGE, fill_color=ORANGE, fill_opacity=0.7, stroke_width=0).move_to([-3.5, -2.75, 0])
        self.play(m.FadeIn(bars), m.FadeIn(small), m.FadeIn(words("lleno: 19", size=26, color=GREEN).move_to([-5.45, -2.15, 0])), m.FadeIn(big), m.FadeIn(words("flaco: 999 999", size=26, color=INK).move_to([-3.5, -2.75, 0]).set_z_index(4)))
        climb = m.VGroup(words("si está ordenado, buscar es bajar:", size=28).move_to([3.8, -2.3, 0]), words("lo que cuesta es la altura", size=28).move_to([3.8, -2.75, 0]))
        self.play(m.FadeIn(climb))
        self.wait(1.5)
        end = words("Lleno es bajito; flaco es casi una lista", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
