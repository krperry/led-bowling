"""Draws the lane, the pins and the score sheet."""
import pygame

import classic
from game import (AIM, AIM_WIDTH, AIMS, LEVELS, POWER, READY, RIGHT_POWER,
                  ROLL, STAND, STANDS, Game)
from panel import BLACK, RED, WHITE, YELLOW, Panel
from pins import HALF_LANE, PINS

CYAN, WOOD = (90, 200, 255), (150, 104, 60)
MIDDLE, WIDE = 420, 58                       # one board in the picture
FRONT, FOUL = 330, 630                       # pin 1, and the foul line


def spot(x: float, part: float) -> tuple[int, int]:
    """A place on the lane; part is how far down the lane it is."""
    return round(MIDDLE + x * WIDE), round(FOUL + (FRONT - FOUL) * part)


def pin_spot(pin: int) -> tuple[int, int]:
    x, back = PINS[pin]
    return round(MIDDLE + x * WIDE), round(FRONT - back * 28)


class Lane(Panel):
    CASE = (74, 30, 78)
    TRIM = (220, 160, 220)

    def draw(self, surface, game: Game) -> None:
        self.sheet(surface, game)
        self.lane(surface)
        for pin in PINS:
            x, y = pin_spot(pin)
            if pin in game.standing:
                self.light(surface, (x, y), "dot", RED, 15)
                self.text(surface, str(pin), (x, y), 16, WHITE)
            else:
                self.light(surface, (x, y), "off")
        self.marks(surface, game)
        if game.state == ROLL and game.roll:
            roll = game.roll
            part = min(1.0, roll.done / roll.seconds)
            x = roll.place(part, game.rules.bumpers)
            if roll.gutter:
                x = roll.gutter * (HALF_LANE + 0.4)
            self.light(surface, spot(x, part), "ring" if roll.gutter
                       else "dot", CYAN, 20)
        elif game.state in (STAND, AIM, READY, POWER):
            self.light(surface, spot(game.player.stand, 0), "dot", CYAN, 20)
        self.bar(surface, (800, 190, 60, 470),
                 game.power if game.state == POWER else 0, LEVELS,
                 (RIGHT_POWER - 1,), "POWER")
        self.others(surface, game)

    def lane(self, surface) -> None:
        color = WHITE if self.contrast else WOOD
        left, right = (MIDDLE + side * HALF_LANE * WIDE for side in (-1, 1))
        for x in (left, right):
            pygame.draw.line(surface, color, (x, 150), (x, FOUL + 40), 4)
            out = x + (30 if x == right else -30)
            pygame.draw.line(surface, color, (out, 150), (out, FOUL + 40), 2)
        pygame.draw.line(surface, WHITE, (left, FOUL - 28),
                         (right, FOUL - 28), 3)
        for stand in range(-STANDS, STANDS + 1):
            self.light(surface, spot(stand, 0), "off")

    def marks(self, surface, game) -> None:
        """The thirteen aims, in front of the pins."""
        aiming = game.state in (AIM, READY, POWER)
        for aim in range(-AIMS, AIMS + 1):
            x = MIDDLE + aim * AIM_WIDTH * WIDE
            lit = aiming and aim == game.aim
            self.light(surface, (round(x), FRONT + 44), "up" if lit
                       else "off", YELLOW, 14)
            self.text(surface, str(abs(aim)), (
                x, FRONT + 72), 14, WHITE if aim else YELLOW)
        if aiming:
            pygame.draw.line(surface, (120, 110, 60),
                             spot(game.player.stand, 0.08),
                             (MIDDLE + game.aim * AIM_WIDTH * WIDE,
                              FRONT + 62), 2)

    def sheet(self, surface, game) -> None:
        """The score sheet of the player whose turn it is."""
        if game.practice:
            self.text(surface, "PRACTICE", (600, 72), 46)
            return
        sheet = game.player.sheet
        totals = sheet.totals()
        wide = 104
        start = 600 - wide * sheet.count // 2
        for number in range(sheet.count):
            box = pygame.Rect(start + number * wide, 24, wide - 6, 92)
            now = number == game.frame - 1
            pygame.draw.rect(surface, BLACK, box, border_radius=6)
            pygame.draw.rect(surface, YELLOW if now else self.TRIM, box,
                             4 if now else 1, border_radius=6)
            self.text(surface, str(number + 1), (box.x + 14, box.y + 14), 15)
            if number < len(sheet.frames):
                self.text(surface, " ".join(sheet.marks(number)),
                          (box.centerx + 8, box.y + 36), 26,
                          self.lit(YELLOW))
            if number < len(totals) and totals[number] is not None:
                self.text(surface, str(totals[number]),
                          (box.centerx, box.y + 70), 26)

    def others(self, surface, game) -> None:
        if game.practice:
            self.text(surface, "CLEARED", (1020, 230), 20)
            self.text(surface, f"{game.cleared} of {game.tried}",
                      (1020, 270), 34)
            return
        self.text(surface, "SCORES", (1020, 200), 20)
        for number, player in enumerate(game.players):
            y = 250 + number * 84
            if number == game.turn:
                self.light(surface, (920, y + 20), "right", YELLOW, 14)
            self.window(surface, (1020, y - 14), f"PLAYER {number + 1}",
                        f"{player.sheet.score:3d}", 20)

    # ---- the original game -----------------------------------------------
    def original(self, surface, game) -> None:
        """Ten pins at the far end, the ball, and a small display."""
        def place(column, row):
            return 600 + column * 54, 640 - row * 38

        for n, x in ((0, 150), (1, 1050))[:len(game.sheets)]:
            self.window(surface, (x, 24), f"PLAYER {n + 1}",
                        f"{game.total(n):3d}", 26)
        self.window(surface, (480, 24), "FRAME", f"{game.frame:2d}", 26)
        self.window(surface, (720, 24), "PINS", f"{game.count:2d}", 26)
        self.text(surface, game.mark.upper(), (600, 118), 18)
        color = WHITE if self.contrast else WOOD
        for side in (-1, 1):
            for off, thick in ((205, 4), (235, 2)):
                x = 600 + side * off
                pygame.draw.line(surface, color, (x, 150), (x, 665), thick)
        for column in range(-classic.EDGE, classic.EDGE + 1):
            self.light(surface, place(column, 0), "off")
        for pin, (column, back) in classic.PINS.items():
            spot = 600 + column * 54, 350 - back * 52
            if pin in game.standing:
                self.light(surface, spot, "dot", RED, 17)
                self.text(surface, str(pin), spot, 16, WHITE)
            else:
                self.light(surface, spot, "off")
        if game.state == classic.ROLL or game.state == classic.READY:
            x, y = place(game.column, game.row)
            if game.in_gutter:
                x = 600 + (220 if game.column > 0 else -220)
            self.light(surface, (x, y), "ring" if game.in_gutter else "dot",
                       CYAN, 18)


def draw_icon(big: pygame.Surface) -> None:
    pygame.draw.rect(big, (74, 30, 78), (0, 0, 1024, 1024),
                     border_radius=180)
    pygame.draw.rect(big, BLACK, (100, 100, 824, 824), border_radius=80)
    for x, y in ((260, 240), (428, 240), (596, 240), (764, 240), (344, 370),
                 (512, 370), (680, 370), (428, 500), (596, 500)):
        pygame.draw.circle(big, RED, (x, y), 52)
    pygame.draw.circle(big, CYAN, (512, 740), 130)
