import manimgx as m
from style import Piece, Space, blend, tex, words, MUTED, AMBER, DEEP, TEAL, GREEN


def f(x, y):
    return 3 - x * x / 2 - y * y / 4


def columns(n):
    side = 2 / n
    faces, total = [], 0
    for i in range(n):
        for j in range(n):
            x, y = i * side, j * side
            h = f(x + side / 2, y + side / 2)
            total += h * side * side
            a, b, c, d = (x, y), (x + side, y), (x + side, y + side), (x, y + side)
            faces.append(([(*p, h) for p in (a, b, c, d)], blend((TEAL, GREEN), h / 3)))
            faces.append(([(*b, 0), (*c, 0), (*c, h), (*b, h)], blend((DEEP, TEAL), h / 5)))
            faces.append(([(*c, 0), (*d, 0), (*d, h), (*c, h)], blend((DEEP, TEAL), h / 3)))
    return faces, total


class Room(Piece):
    def construct(self):
        space = Space(center=(-3.5, -1.0), unit=1.22, turn=30, tilt=28)
        title = words("El volumen que hay debajo de una superficie", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        formula = tex(r"f(x, y) = 3 - \tfrac{x^2}{2} - \tfrac{y^2}{4}", size=42).move_to([3.8, 2.1, 0])
        region = words("sobre el cuadrado $[0, 2] \\times [0, 2]$", size=30, color=MUTED).move_to([3.8, 1.4, 0])
        base = space.patch([(0, 0, 0), (2, 0, 0), (2, 2, 0), (0, 2, 0)], MUTED, 0.2, layer=0)
        roof = space.surface(lambda x, y: (x, y, f(x, y)), (0, 2), (0, 2), steps=(10, 10), colors=(TEAL, GREEN), opacity=0.75, layer=2)
        self.play(m.FadeIn(title), m.FadeIn(space.axes(reach=2.4, height=3.3)), m.FadeIn(base))
        self.play(m.FadeIn(roof), m.FadeIn(formula), m.FadeIn(region))
        self.wait(0.8)

        shown, count, number = roof, None, None
        for n in (2, 4, 8):
            faces, total = columns(n)
            block = space.solid(faces, opacity=1, edge=1.2, layer=1)
            label = words(f"{n * n} columnas", size=34, color=MUTED).move_to([3.8, 0.5, 0])
            sum_text = m.DecimalNumber(total, num_decimal_places=3, font_size=60, color=AMBER).move_to([3.8, -0.2, 0])
            leaving = [m.FadeOut(shown)] + ([m.FadeOut(count), m.FadeOut(number)] if count else [])
            self.play(*leaving, run_time=0.4)
            self.play(m.FadeIn(block), m.FadeIn(label), m.FadeIn(sum_text), run_time=0.7)
            shown, count, number = block, label, sum_text
            self.play(space.turn.animate.set_value({2: 55, 4: 35, 8: 50}[n]), run_time=1.8)
        whole = space.surface(lambda x, y: (x, y, f(x, y)), (0, 2), (0, 2), steps=(10, 10), colors=(TEAL, GREEN), opacity=0.35, layer=2)
        self.play(m.FadeOut(shown), m.FadeOut(count), m.FadeOut(number), m.FadeIn(whole))

        cut = m.ValueTracker(0.02)

        def slab():
            x = cut.get_value()
            top = [(x, 2 * k / 20, f(x, 2 * k / 20)) for k in range(21)]
            return m.Polygon(*[space.at(p) for p in [(x, 0, 0), *top, (x, 2, 0)]], color=AMBER, fill_color=AMBER,
                             fill_opacity=0.6, stroke_width=2)

        slice_ = space.live(slab, 3)
        area = tex(r"A(x) = \int_0^2 f(x, y)\, dy = \tfrac{16}{3} - x^2", size=38, color=AMBER).move_to([3.8, 0.4, 0])
        self.play(m.FadeIn(slice_), m.FadeIn(area))
        self.play(cut.animate.set_value(2), run_time=3)
        volume = tex(r"\int_0^2 \left(\tfrac{16}{3} - x^2\right) dx = 8", size=42).move_to([3.8, -0.9, 0])
        self.play(m.FadeIn(volume))
        self.play(cut.animate.set_value(0.6), run_time=1.6)
        exact = tex(r"\iint_R f\, dA = 8", size=50, color=GREEN).move_to([3.8, -2.3, 0])
        self.play(m.FadeIn(exact))
        end = words("Con columnas o con tajadas, el volumen es el mismo", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
