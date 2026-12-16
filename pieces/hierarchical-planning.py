import manimgx as m
from style import Piece, flight, bow, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, PURPLE, INK

LEFT, WIDE, TALL = -6.65, 6.3, 0.5
SHADES = [BLUE, GREEN, ORANGE]


def block(level, k, color, text="", size=26):
    many = 3 ** level
    width = WIDE / many
    x, y = LEFT + width * (k + 0.5), 2.15 - 0.66 * level
    gap = 0.1 if level < 3 else 0.06
    box = m.Rectangle(width=width - gap, height=TALL, color=color, fill_color=color, fill_opacity=0.35, stroke_width=2.5).move_to([x, y, 0])
    return m.VGroup(box, words(text, size=size).move_to([x, y, 0])) if text else m.VGroup(box)


def dot(column, row):
    return [-5.9 + 0.95 * column, -0.95 - 0.58 * row, 0]


def region(columns, rows, color, dashed=False):
    a, b = dot(columns[0], rows[0]), dot(columns[1], rows[1])
    shape = m.RoundedRectangle(width=b[0] - a[0] + 0.6, height=a[1] - b[1] + 0.46, corner_radius=0.2, color=color, fill_color=color, fill_opacity=0.25, stroke_width=3)
    return shape.move_to([(a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 0])


class Room(Piece):
    def construct(self):
        title = words("Ir al aeropuerto, primero a grandes rasgos", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        top = block(0, 0, AMBER, "Ir(Casa, SFO)", 30)
        one = words("una sola acción, de alto nivel", size=28, color=AMBER).move_to([3.8, 2.15, 0])
        self.play(m.FadeIn(title), m.FadeIn(top), m.FadeIn(one))
        self.wait(0.9)
        names = ["Manejar", "Bus", "Registrarse"]
        second = m.VGroup(*[block(1, k, SHADES[k], names[k]) for k in range(3)])
        two = words("se refina en tres pasos, o en un taxi", size=28).move_to([3.8, 1.5, 0])
        self.play(m.LaggedStart(*[m.FadeIn(part) for part in second], lag_ratio=0.3), m.FadeIn(two), run_time=1.2)
        self.wait(0.8)
        small = ["salir", "vía", "parar", "pagar", "subir", "bajar", "fila", "peso", "pase"]
        third = m.VGroup(*[block(2, k, SHADES[k // 3], small[k], 19) for k in range(9)])
        three = words("cada paso se vuelve a refinar", size=28).move_to([3.8, 0.85, 0])
        self.play(m.LaggedStart(*[m.FadeIn(part) for part in third], lag_ratio=0.12), m.FadeIn(three), run_time=1.3)
        self.wait(0.5)
        fourth = m.VGroup(*[block(3, k, SHADES[k // 9]) for k in range(27)])
        four = words("hasta llegar a 27 acciones que sí se ejecutan", size=28).move_to([3.8, 0.2, 0])
        self.play(m.LaggedStart(*[m.FadeIn(part) for part in fourth], lag_ratio=0.05), m.FadeIn(four), run_time=1.5)
        self.wait(0.8)
        flat = m.VGroup(words("sin niveles, 3 opciones en cada acción:", size=28, color=RED).move_to([3.8, -0.5, 0]), tex(r"3^{27} \approx 7.6 \cdot 10^{12}", size=36, color=RED).move_to([3.8, -0.97, 0]))
        self.play(m.FadeIn(flat))
        self.wait(0.8)
        tiers = m.VGroup(words("con niveles, 13 decisiones entre 2 maneras:", size=28, color=GREEN).move_to([3.8, -1.5, 0]), tex(r"2^{13} = 8192", size=36, color=GREEN).move_to([3.8, -1.97, 0]))
        spots = m.VGroup(*[part[0].copy().set_stroke(INK, 5) for part in (top, *second, *third)])
        self.play(m.FadeIn(tiers), m.FadeIn(spots))
        self.wait(1)
        self.play(m.FadeOut(spots), run_time=0.4)

        grid = m.VGroup(*[m.Dot(dot(x, y), radius=0.07, color=MUTED) for x in range(6) for y in range(4)]).set_z_index(3)
        aim = region((4, 5), (2, 3), PURPLE)
        home = words("casa", size=22, color=MUTED).move_to([dot(0, 1)[0] - 0.5, dot(0, 1)[1], 0])
        sign = words("meta", size=22, color=PURPLE).move_to([dot(5, 2)[0] + 0.72, dot(5, 2)[1] - 0.28, 0])
        sure = words("¿sirve el plan? se sabe sin refinarlo:", size=28, color=MUTED).move_to([3.8, -2.6, 0])
        self.play(m.FadeIn(grid), m.FadeIn(aim), m.FadeIn(home), m.FadeIn(sign), m.FadeIn(sure))
        near = region((1, 1), (1, 2), BLUE)
        starts = [dot(1, 1), dot(1, 2)]
        self.play(m.FadeIn(near), *[m.FadeIn(flight(bow(dot(0, 1), end, 0.25 if k == 0 else -0.2, 0.1, 0.12), BLUE, 4, 0.15)) for k, end in enumerate(starts)], run_time=0.8)
        self.wait(0.4)
        far = region((3, 4), (1, 2), GREEN)
        ends = [(dot(1, 1), dot(3, 1), 0.15), (dot(1, 1), dot(4, 1), 0.22), (dot(1, 2), dot(3, 2), -0.15), (dot(1, 2), dot(4, 2), -0.22)]
        self.play(m.FadeIn(far), *[m.FadeIn(flight(bow(a, b, bend, 0.1, 0.12), GREEN, 4, 0.15)) for a, b, bend in ends], run_time=0.8)
        hit = m.Circle(radius=0.17, color=AMBER, stroke_width=6).move_to(dot(4, 2)).set_z_index(5)
        touch = words("lo que puede alcanzar toca la meta", size=28, color=AMBER).move_to([3.8, -3.05, 0])
        self.play(m.FadeIn(hit), m.FadeIn(touch))
        self.wait(1.5)
        end = words("Se decide lo grande primero y los detalles al final", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
