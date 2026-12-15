import manimgx as m
from style import Piece, tex, words, INK, MUTED, DIM, BLUE, TEAL, AMBER, RED, GREEN


class Room(Piece):
    def construct(self):
        title = words("Una llave pública y una llave privada", size=34, color=MUTED).to_edge(m.UP, buff=0.6)
        self.play(m.FadeIn(title))
        keys = m.VGroup(
            tex(r"n = 11 \cdot 13 = 143", size=38),
            tex(r"\varphi(n) = 10 \cdot 12 = 120", size=38),
            tex(r"e = 7,\quad d = 103", size=38),
            tex(r"7 \cdot 103 = 721 \equiv 1 \pmod{120}", size=34, color=MUTED),
        ).arrange(m.DOWN, aligned_edge=m.LEFT, buff=0.35).move_to([-3.4, 1.0, 0])
        for line in keys:
            self.play(m.Write(line), run_time=0.9)
        public = m.SurroundingRectangle(m.VGroup(keys[0]), color=BLUE, buff=0.12)
        public_name = words("pública: $(143, 7)$", size=30, color=BLUE).move_to([2.6, 2.0, 0])
        private_name = words("privada: $103$", size=30, color=RED).move_to([2.6, 1.3, 0])
        self.play(m.Create(public), m.FadeIn(public_name), m.FadeIn(private_name))
        self.wait(1.2)

        message = tex("9", size=64, color=INK).move_to([-4.6, -2.0, 0])
        locked = tex("48", size=64, color=BLUE).move_to([0, -2.0, 0])
        back = tex("9", size=64, color=GREEN).move_to([4.6, -2.0, 0])
        go = m.Arrow(message.get_right(), locked.get_left(), buff=0.3, color=BLUE)
        come = m.Arrow(locked.get_right(), back.get_left(), buff=0.3, color=RED)
        go_label = tex(r"9^{7} \bmod 143", size=32, color=BLUE).next_to(go, m.UP, buff=0.2)
        come_label = tex(r"48^{103} \bmod 143", size=32, color=RED).next_to(come, m.UP, buff=0.2)
        self.play(m.FadeIn(message))
        self.play(m.GrowArrow(go), m.FadeIn(go_label))
        self.play(m.FadeIn(locked))
        self.wait(1)
        self.play(m.GrowArrow(come), m.FadeIn(come_label))
        self.play(m.FadeIn(back))
        self.wait(1)
        why = words("Funciona por Euler: $m^{ed} \\equiv m \\pmod n$", size=34, color=AMBER).to_edge(m.DOWN, buff=0.4)
        self.play(m.FadeIn(why))
        end = words("Calcular $d$ exige factorizar $n$", size=34).to_edge(m.UP, buff=0.6)
        self.play(m.Transform(title, end))
        self.wait(3)
