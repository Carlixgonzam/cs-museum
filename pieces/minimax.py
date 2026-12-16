import manimgx as m
from style import Piece, tex, words, MUTED, DIM, BLUE, GREEN, AMBER, ORANGE, RED, INK

LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]
ROOT = "XO  O OXX"
SHADES = {1: GREEN, 0: MUTED, -1: RED}


def winner(board):
    return next((board[a] for a, b, c in LINES if board[a] != " " and board[a] == board[b] == board[c]), None)


def after(board, player):
    return [board[:k] + player + board[k + 1:] for k in range(9) if board[k] == " "]


def value(board, player, known):
    if (board, player) not in known:
        won = winner(board)
        if won or " " not in board:
            known[(board, player)] = {"X": 1, "O": -1, None: 0}[won]
        else:
            known[(board, player)] = (max if player == "X" else min)(value(near, "O" if player == "X" else "X", known) for near in after(board, player))
    return known[(board, player)]


def draw(board, x, y, side, old=None):
    reach = 1.5 * side
    parts = [m.Line([x + dx * side, y - reach, 0], [x + dx * side, y + reach, 0], color=MUTED, stroke_width=2) for dx in (-0.5, 0.5)]
    parts += [m.Line([x - reach, y + dy * side, 0], [x + reach, y + dy * side, 0], color=MUTED, stroke_width=2) for dy in (-0.5, 0.5)]
    for k, mark in enumerate(board):
        cx, cy, r = x + side * (k % 3 - 1), y - side * (k // 3 - 1), side * 0.28
        fresh = old is not None and old[k] == " "
        if mark == "X":
            color = AMBER if fresh else BLUE
            parts += [m.Line([cx - r, cy - r, 0], [cx + r, cy + r, 0], color=color, stroke_width=4), m.Line([cx - r, cy + r, 0], [cx + r, cy - r, 0], color=color, stroke_width=4)]
        elif mark == "O":
            parts.append(m.Circle(radius=r * 1.1, color=AMBER if fresh else ORANGE, stroke_width=4).move_to([cx, cy, 0]))
    return m.VGroup(*parts)


class Room(Piece):
    def construct(self):
        known = {}
        value(" " * 9, "X", known)
        title = words("Pensar en la respuesta del otro", size=36, color=MUTED).to_edge(m.UP, buff=0.5)
        rootspot = (-3.6, 1.85)
        self.play(m.FadeIn(title), m.FadeIn(draw(ROOT, *rootspot, 0.33)))
        turn = words("juega X y quedan tres casillas", size=28, color=BLUE).move_to([3.8, 2.1, 0])
        score = words("al final: 1 gana X, 0 empate, $-1$ gana O", size=28, color=MUTED).move_to([3.8, 1.6, 0])
        self.play(m.FadeIn(turn), m.FadeIn(score))
        self.wait(0.6)

        def link(a, b, top, low, color=MUTED, width=3):
            return m.Line([a[0], a[1] - top, 0], [b[0], b[1] + low, 0], color=color, stroke_width=width)

        children, branches, leaves = after(ROOT, "X"), [], []
        spots = [(-5.8, -0.05), (-3.6, -0.05), (-1.4, -0.05)]
        for child, spot in zip(children, spots):
            branches.append(link(rootspot, spot, 0.55, 0.5))
        self.play(*[m.FadeIn(branch) for branch in branches], *[m.FadeIn(draw(child, *spot, 0.28, ROOT)) for child, spot in zip(children, spots)])
        self.wait(0.6)
        parts = []
        for child, spot in zip(children, spots):
            row = []
            for dx, near in zip((-0.52, 0.52), after(child, "O")):
                low = (spot[0] + dx, -1.8)
                last = near if winner(near) else after(near, "X")[0]
                parts += [m.FadeIn(link(spot, low, 0.47, 0.42)), m.FadeIn(draw(last, *low, 0.24, child))]
                row.append((value(near, "X", known), low))
            leaves.append(row)
        reply = words("responde O, y X llena la que queda", size=28, color=ORANGE).move_to([3.8, 1.0, 0])
        self.play(*parts, m.FadeIn(reply), run_time=1)
        self.wait(0.6)
        self.play(m.LaggedStart(*[m.FadeIn(tex(str(number), size=36, color=SHADES[number]).move_to([low[0], -2.5, 0])) for row in leaves for number, low in row], lag_ratio=0.2), run_time=1.4)
        self.wait(0.5)
        low = words("O escoge el menor", size=28, color=ORANGE).move_to([3.8, 0.35, 0])
        self.play(m.FadeIn(low))
        worths = []
        for row, spot in zip(leaves, spots):
            worth = min(number for number, _ in row)
            worths.append(worth)
            pick = next(place for number, place in row if number == worth)
            self.play(m.FadeIn(link(spot, pick, 0.47, 0.42, ORANGE, 7)), m.FadeIn(tex(str(worth), size=40, color=SHADES[worth]).move_to([spot[0] + 0.72, spot[1], 0])), run_time=0.6)
            self.wait(0.2)
        high = words("X escoge el mayor de esos", size=28, color=BLUE).move_to([3.8, -0.15, 0])
        top = max(worths)
        self.play(m.FadeIn(high), m.FadeIn(link(rootspot, spots[worths.index(top)], 0.55, 0.5, BLUE, 8)), m.FadeIn(tex(str(top), size=44, color=INK).move_to([rootspot[0] + 0.85, rootspot[1], 0])))
        self.wait(0.8)
        trap = words("si O juega bien, las otras dos pierden", size=28, color=RED).move_to([3.8, -0.8, 0])
        self.play(m.FadeIn(trap))
        self.wait(0.8)
        whole = m.VGroup(words(f"el triqui completo tiene ${len(known):,}$ tableros".replace(",", r"\,"), size=28).move_to([3.8, -1.6, 0]), words("y vale 0: jugando bien, siempre empata", size=28).move_to([3.8, -2.05, 0]))
        self.play(m.FadeIn(whole))
        self.wait(1.5)
        end = words("La mejor jugada es la que resiste la peor respuesta", size=36).to_edge(m.UP, buff=0.5)
        self.play(m.FadeOut(title), m.FadeIn(end))
        self.wait(3)
