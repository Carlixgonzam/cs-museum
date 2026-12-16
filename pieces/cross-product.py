import manimgx as m
from style import Piece, Space, grow, tex, words, MUTED, BLUE, TEAL, AMBER, RED, GREEN

U = (2, -1, 0)
V = (1, 1, 0)


class Room(Piece):
    def construct(self):
        space = Space(center=(-3.6, -0.4), unit=0.95, turn=-30)
        title = words("Dos vectores y uno perpendicular a ambos", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        axes = m.VGroup(space.floor(2), space.axes(reach=2.6, height=3.1, below=3.1))
        folded = m.ValueTracker(0)

        def v_now():
            t = folded.get_value()
            return tuple((1 - t) * a + t * 0.6 * b for a, b in zip(V, U))

        def height():
            x, y, _ = v_now()
            return U[0] * y - U[1] * x

        self.play(m.FadeIn(title), m.FadeIn(axes))
        u = space.arrow(U, BLUE)
        u_name = space.label("u", U, color=BLUE)
        v_grown = m.ValueTracker(0)
        v = space.live(lambda: space.pointer((0, 0, 0), [v_grown.get_value() * c for c in v_now()], TEAL), 3)
        v_name = tex("v", size=38, color=TEAL).set_z_index(6)
        v_name.add_updater(lambda t: t.move_to(space.outside(v_now(), 0.32 - 0.12 * folded.get_value())))
        grow(self, u)
        self.add(v)
        self.play(v_grown.animate.set_value(1), m.FadeIn(u_name), m.FadeIn(v_name))
        given = tex(r"u = (2, -1, 0) \quad v = (1, 1, 0)", size=40).move_to([3.7, 2.1, 0])
        self.play(m.FadeIn(given))

        def floor():
            a = v_now()
            corners = [(0, 0, 0), U, (U[0] + a[0], U[1] + a[1], 0), a]
            return m.Polygon(*[space.at(c) for c in corners], color=AMBER, fill_color=AMBER, fill_opacity=0.35, stroke_width=1.5)

        area = space.live(floor, 1)
        self.play(m.FadeIn(area))
        up_grown = m.ValueTracker(0)
        up = space.live(lambda: space.pointer((0, 0, 0), (0, 0, up_grown.get_value() * height()), GREEN, 8), 4)
        self.add(up)
        self.play(up_grown.animate.set_value(1), run_time=1.4)
        answer = tex(r"u \times v = (0, 0, 3)", size=46, color=GREEN).move_to([3.7, 1.1, 0])
        self.play(m.FadeIn(answer))
        corners = m.VGroup(space.square_corner(U, (0, 0, 1)), space.square_corner(V, (0, 0, 1)))
        self.play(m.FadeIn(corners))
        self.play(space.turn.animate.set_value(35), run_time=3.2)
        length = words("su largo es el área del paralelogramo: 3", size=30, color=AMBER).next_to(answer, m.DOWN, buff=0.3)
        self.play(m.FadeIn(length))
        self.wait(1)

        down = space.arrow((0, 0, -3), RED, width=8, layer=0)
        other = tex(r"v \times u = (0, 0, -3)", size=46, color=RED).move_to([3.7, -0.5, 0])
        grow(self, down, run_time=1.2)
        turned = words("al cambiar el orden, se voltea", size=30, color=MUTED).next_to(other, m.DOWN, buff=0.25)
        self.play(m.FadeIn(other), m.FadeIn(turned))
        self.wait(1.6)

        self.play(m.FadeOut(corners), m.FadeOut(u_name), m.FadeOut(v_name), m.FadeOut(other), m.FadeOut(turned), down.grown.animate.set_value(0))
        self.remove(down)
        end = words("Si los vectores se alinean, el producto cruz es cero", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end), m.FadeOut(answer), m.FadeOut(length))
        number = m.always_redraw(lambda: m.DecimalNumber(abs(height()), num_decimal_places=1, font_size=66, color=GREEN).move_to([3.7, 0.3, 0]))
        label = words("área", size=32, color=MUTED).move_to([3.7, 1.1, 0])
        self.play(m.FadeIn(number), m.FadeIn(label))
        self.play(folded.animate.set_value(1), run_time=3)
        self.wait(2.6)
