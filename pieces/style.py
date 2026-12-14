import manimgx as m

BG = "#000000"
INK = "#FFFFFF"
MUTED = "#8B949E"
DIM = "#3A414A"
BLUE = "#3B7DD8"
DEEP = "#2D5F8A"
TEAL = "#1F9E89"
GREEN = "#5CC48E"
AMBER = "#F7D96F"
ORANGE = "#C8734A"
RED = "#E06C5E"
PURPLE = "#8E5CC4"

RAINBOW = [BLUE, TEAL, GREEN, AMBER, ORANGE, RED, PURPLE]


def tex(*parts, size=40, color=INK):
    return m.MathTex(*parts, font_size=size, color=color)


def words(s, size=32, color=INK):
    return m.Tex(s, font_size=size, color=color)


class Piece(m.Scene):
    def setup(self):
        self.camera.background_color = BG
