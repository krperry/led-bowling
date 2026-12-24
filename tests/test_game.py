"""The rules of LED Bowling, with no window, sound or real clock."""
import random

import pytest
from helpers import ROOT                                       # noqa: F401

import pins
from engine import TICK
from game import (AIM, AIM_WIDTH, AIMS, FALL, HALF_LANE, HOOKS, LEVELS,
                  METER_STEP, OVER, POWER, READY, RIGHT_POWER, ROLL, SHOW,
                  STAND, STANDS, Game, Roll, Rules, Sheet, pin_aim)
from pins import PINS, RACK


def sheet(*balls, frames=10):
    out = Sheet(frames)
    for ball in balls:
        assert not out.over
        out.add(ball)
    return out


def bowl(game, aim=1, power=RIGHT_POWER, stand=0, hook=0):
    """One whole ball, for a game in which the player moves the aim."""
    assert game.state == STAND
    while game.player.stand != stand:
        game.move(1 if stand > game.player.stand else -1)
    game.confirm()
    for _ in range(abs(aim)):
        game.move(1 if aim > 0 else -1)
    game.confirm()
    game.press()
    game.update(METER_STEP * (power - 1) + TICK)
    game.release()
    for _ in range(abs(hook)):
        game.bend(1 if hook > 0 else -1)
    for _ in range(2000):
        if game.state in (STAND, OVER):
            return
        game.tick()
    raise AssertionError("the ball never ended")


def steady(**rules):
    game = Game(Rules(**{"sweep": 0.0, **rules}), 3)
    game.dice.gauss = lambda *_: 0.0
    return game


# ---- scoring -------------------------------------------------------------
@pytest.mark.parametrize("balls, score", [
    ([10] * 12, 300), ([0] * 20, 0), ([9, 0] * 10, 90), ([4, 5] * 10, 90),
    ([5] * 21, 150), ([9, 1] * 10 + [9], 190),
    ([10, 0, 0] * 5, 50),
    ([10, 7, 3, 9, 0, 10, 0, 8, 8, 2, 0, 6, 10, 10, 10, 8, 1], 167),
    ([0] * 18 + [10, 10, 10], 30), ([0] * 18 + [10, 0, 10], 20),
    ([0] * 18 + [0, 10, 10], 20), ([0] * 18 + [10, 3, 4], 17),
    ([0] * 18 + [3, 7, 5], 15), ([0] * 18 + [3, 4], 7),
    ([10, 9, 1] * 5 + [10], 200)])
def test_scores(balls, score):
    done = sheet(*balls)
    assert done.over and done.score == done.totals()[-1] == score


def test_a_total_waits_for_its_bonus_balls():
    assert sheet(10).totals() == [None]
    assert sheet(10, 3).totals() == [None, None]
    assert sheet(10, 3, 4).totals() == [17, 24]
    assert sheet(6, 4).totals() == [None]
    assert sheet(6, 4, 5).totals() == [15, None]
    assert sheet(10, 10, 5).totals() == [25, None, None]
    assert sheet(3).totals() == [None] and sheet(3).score == 3


def test_frames_are_written_as_usual():
    done = sheet(10, 7, 3, 9, 0, 0, 10, *[0] * 10, 10, 0, 10)
    assert [done.marks(i) for i in range(10)] == [
        "X", "7/", "9-", "-/", "--", "--", "--", "--", "--", "X-/"]
    last = [0] * 18
    assert sheet(*last, 10, 10, 10).marks(9) == "XXX"
    assert sheet(*last, 4, 6, 10).marks(9) == "4/X"
    assert sheet(*last, 10, 4, 6).marks(9) == "X4/"


def test_the_last_frame_sets_new_pins_after_a_strike_or_spare():
    last = [0] * 18
    for balls, fresh, over in (
            ([10], True, False), ([10, 10], True, False),
            ([10, 0], False, False), ([10, 4], False, False),
            ([4], False, False), ([4, 6], True, False),
            ([0, 10], True, False), ([4, 5], False, True)):
        now = sheet(*last, *balls)
        assert (now.fresh_rack(), now.over) == (fresh, over), balls


# ---- pins ----------------------------------------------------------------
def test_the_pins_stand_in_a_triangle():
    assert len(PINS) == 10 and PINS[1] == (0, 0)
    rows = sorted({back for _, back in PINS.values()})
    assert [sum(b == row for _, b in PINS.values()) for row in rows] == [
        1, 2, 3, 4]
    for left, right in ((2, 3), (4, 6), (7, 10), (8, 9)):
        assert PINS[left][0] == -PINS[right][0]


def test_a_ball_takes_only_pins_that_stand_and_each_once():
    dice = random.Random(1)
    for _ in range(150):
        standing = frozenset(p for p in PINS if dice.random() < 0.6)
        falls = [pin for _, pin in pins.knock(
            standing, dice.uniform(-3.5, 3.5), dice.uniform(-0.1, 0.1),
            dice.uniform(8, 20))]
        assert len(set(falls)) == len(falls) and set(falls) <= standing


def test_left_and_right_are_the_same():
    mirror = {1: 1, 2: 3, 3: 2, 4: 6, 5: 5, 6: 4, 7: 10, 8: 9, 9: 8, 10: 7}
    for x in (0.5, 1.4, 2.3, 3.1):
        right = {p for _, p in pins.knock(RACK, x, 0, 15)}
        left = {mirror[p] for _, p in pins.knock(RACK, -x, 0, 15)}
        assert len(right ^ left) <= 1


def test_each_pin_can_be_hit_alone():
    for pin in PINS:
        assert [p for _, p in pins.knock(
            frozenset({pin}), pin_aim(pin) * AIM_WIDTH, 0, 15.8)] == [pin]


def test_beside_the_first_pin_is_best():
    def average(aim):
        total = 0
        for seed in range(40):
            game = Game(Rules(sweep=0.0, leaves=(tuple(RACK),)), seed)
            bowl(game, aim)
            total += [e for e in game.take_events()
                      if e[0] == "tried"][0][1]
        return total / 40
    best, middle, far = average(1), average(0), average(4)
    assert best > 9 and best > middle > far


# ---- a turn --------------------------------------------------------------
def test_each_part_takes_only_its_own_keys():
    game = Game(Rules(), 1)
    game.press()
    game.release()
    game.bend(1)
    assert game.state == STAND and not game.events
    game.move(1)
    assert game.player.stand == 1
    game.confirm()
    game.move(1)                         # the aim moves by itself
    game.press()
    assert game.state == AIM and game.player.stand == 1
    game.confirm()
    aim = game.aim
    game.move(1)
    game.confirm()
    game.bend(1)
    assert game.state == READY and game.aim == aim
    game.press()
    assert game.state == POWER
    for key in (lambda: game.move(1), game.confirm, game.back,
                lambda: game.bend(1)):
        key()
        assert game.state == POWER
    game.release()
    assert game.state == ROLL
    game.press()
    game.confirm()
    game.back()
    assert game.state == ROLL


def test_there_are_seven_places_to_stand():
    game, seen = Game(), set()
    for way in (-1, 1):
        for _ in range(9):
            game.move(way)
            seen.add(game.player.stand)
    assert sorted(seen) == list(range(-STANDS, STANDS + 1))
    assert ("edge",) in game.events


def test_the_aim_moves_across_and_back():
    game = Game(Rules(), 1)
    game.confirm()
    seen = [game.aim]
    for _ in range(26):
        game.update(game.rules.sweep)
        seen.append(game.aim)
    there = list(range(-AIMS, AIMS + 1))
    assert seen == there + there[-2::-1] + [-5, -4]


def test_slow_headphones_get_the_aim_and_power_they_heard():
    def stop(delay, wait):
        game = Game(Rules(), 1)
        game.confirm()
        game.update(wait)
        game.confirm(delay)
        return game.aim
    assert stop(0, 0.6) == -4 and stop(0.05, 0.6) == -4
    assert stop(0.15, 0.6) == -5 and stop(0.2, 0.1) == -6
    assert stop(0.2, 0.25 * 13 + 0.1) == 6     # just after it turned
    for delay, power in ((0, 7), (0.1, 6)):
        game = steady()
        game.confirm()
        game.confirm()
        game.press()
        game.update(METER_STEP * 6 + 0.05)
        game.release(delay)
        assert game.roll.power == power


def test_the_power_climbs_and_lets_go_by_itself_at_the_top():
    game = steady()
    game.confirm()
    game.confirm()
    game.press()
    game.update(5)
    assert [e[1] for e in game.events if e[0] == "meter"] == list(
        range(1, LEVELS + 1))
    assert ("throw", LEVELS) in game.events


def test_you_can_go_back_while_the_ball_is_in_your_hand():
    game = Game()
    game.confirm()
    game.back()
    assert game.state == STAND
    game.confirm()
    game.confirm()
    game.back()
    assert game.state == STAND and game.player.count.balls == 0


# ---- the ball ------------------------------------------------------------
def test_wrong_power_goes_less_straight():
    def spread(power):
        out = []
        for seed in range(200):
            game = Game(Rules(sweep=0.0), seed)
            game.throw(power)
            out.append(abs(game.roll.target))
        return sum(out) / 200
    assert spread(RIGHT_POWER) < spread(9) < spread(2) < 0.6


def test_a_ball_off_the_lane_hits_nothing():
    game = steady()
    game.player.stand = 3
    game.confirm()
    game.aim = 6
    game.confirm()
    game.press()
    game.release()
    game.roll.target = 4.2
    game.update(6)
    kinds = [e[0] for e in game.events]
    assert "gutter" in kinds and "pin" not in kinds
    assert ("ball", 0, False, False, True) in game.events
    assert game.standing == RACK and game.player.count.gutters == 1


def test_bumpers_keep_the_ball_on_the_lane():
    roll = Roll(3, 5.0, 15, 2, 7, hook=3)
    assert max(abs(roll.place(i / 50, True)) for i in range(51)) < HALF_LANE
    assert abs(roll.place(1)) > HALF_LANE


def test_hooks_bend_the_ball_early_in_the_roll():
    plain = steady(hook=True)
    bent = steady(hook=True)
    for game, presses in ((plain, 0), (bent, 5)):
        game.confirm()
        game.confirm()
        game.press()
        game.update(METER_STEP * 6 + TICK)
        game.release()
        for _ in range(presses):
            game.bend(-1)
    assert bent.roll.hook == -HOOKS and ("no hook",) in bent.events
    assert plain.roll.place(0.4) == bent.roll.place(0.4)
    assert bent.roll.place(1) < plain.roll.place(1) - 1
    bent.update(bent.roll.seconds * 0.6)
    bent.bend(1)
    assert bent.roll.hook == -HOOKS      # too late
    none = steady()
    none.state, none.roll = ROLL, Roll(0, 0, 15, 2, 7)
    none.bend(1)
    assert none.roll.hook == 0


def test_the_ball_is_told_along_the_way():
    game = steady()
    bowl(game, 5, stand=-3)
    rolls = [e for e in game.events if e[0] == "roll"]
    assert [r[1] for r in rolls] == list(range(1, 12))
    assert [r[2] for r in rolls] == sorted(r[2] for r in rolls)


# ---- whole games ---------------------------------------------------------
def test_strikes_and_spares_in_play():
    game = steady()
    game.confirm()
    game.state, game.roll = FALL, Roll(0, 0, 15, 2, 7)
    game.fallen, game.standing = list(RACK), frozenset()
    game.timer = 1.0
    game.tick()
    assert ("ball", 10, True, False, False) in game.events
    assert game.state == SHOW
    game.update(1.2)
    assert game.frame == 2 and game.standing == RACK
    for down in ({1, 2, 3}, RACK - {1, 2, 3}):
        game.state, game.timer = FALL, 1.0
        game.fallen, game.standing = list(down), game.standing - down
        game.update(TICK)
        game.update(1.2)
    assert game.events[-2] == ("ball", 7, False, True, False)
    assert game.player.count.spares == 1 and game.frame == 3


@pytest.mark.parametrize("players", [1, 2, 3, 4])
def test_players_take_turns_frame_by_frame(players):
    game, turns = Game(Rules(players, sweep=0.0), 5), []
    dice = random.Random(4)
    while game.state != OVER:
        now = (game.frame, game.turn)
        if not turns or turns[-1] != now:
            turns.append(now)
        bowl(game, dice.randint(-6, 6), dice.randint(1, 10))
    assert turns == [(f, p) for f in range(1, 11) for p in range(players)]
    for player in game.players:
        assert player.sheet.over and len(player.sheet.frames) == 10
        balls = [b for f in player.sheet.frames for b in f]
        assert len(balls) == player.count.balls
        assert None not in player.sheet.totals()


def test_perfect_game_in_play(monkeypatch):
    monkeypatch.setattr(pins, "knock", lambda standing, *_: [
        (0.1, pin) for pin in sorted(standing)])
    game = steady()
    while game.state != OVER:
        bowl(game)
    assert game.player.sheet.score == 300
    assert game.player.count.balls == game.player.count.strikes == 12


def test_spare_practice_goes_on_when_the_pins_are_down():
    game = steady(leaves=((10,), (7,)))
    bowl(game, -5)
    assert game.standing == {10} and (game.cleared, game.tried) == (0, 1)
    bowl(game, 5)
    assert game.standing == {7} and (game.cleared, game.tried) == (1, 2)
    bowl(game, -5)
    assert game.standing == {10} and game.cleared == 2


def test_the_same_seed_and_presses_give_the_same_game():
    def play(seed, step):
        game, dice = Game(Rules(hook=True), seed), random.Random(8)
        for _ in range(900):
            dice.choice((lambda: game.move(1), lambda: game.move(-1),
                         game.confirm, game.press, game.release,
                         lambda: game.bend(1)))()
            for _ in range(round(0.1 / step)):
                game.update(step)
        return game.take_events()
    assert play(1, 0.01) == play(1, 0.05) == play(1, 0.002)
    assert play(1, 0.01) != play(2, 0.01)
