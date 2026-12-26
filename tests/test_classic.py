"""The original Bowling, checked against its manual."""
import random

import pygame
import pytest
from helpers import heard, make_app, run_for

import handheld
import main
import shell
from classic import (EDGE, FALL, LAST, OVER, RACK, READY, ROLL, SPEEDS,
                     Original, Rules)
from original import KIND


def throw(game, start=0, *leans):
    """Roll one ball. leans are the tilts, one for each row."""
    while game.start != start:
        game.move(1 if start > game.start else -1)
    game.roll()
    for way in leans:
        if way:
            game.lean(way)
            game.lean(0)
        game.update(game.row_time)
    while game.state not in (READY, OVER):
        game.update(0.01)


def pins(game, count):
    """Pretend that a ball knocks down so many pins."""
    left = sorted(game.standing)
    game.knock = lambda: left[:count]
    throw(game)


def play(*balls, **more):
    game = Original(Rules(**more))
    for ball in balls:
        pins(game, ball)
    return game


def kinds(game):
    return [event[0] for event in game.take_events()]


def test_the_score_of_real_bowling():
    assert play(*[10] * 12).total(0) == 300
    assert play(*[9, 1] * 10, 9).total(0) == 190
    assert play(*[3, 4] * 10).total(0) == 70


def test_a_mark_waits_for_the_next_balls():
    game = play(3, 4, 10)
    assert game.total(0) == 7 and game.mark == "strike"
    pins(game, 5)
    pins(game, 2)
    assert game.total(0) == 7 + 17 + 7 and game.mark == "no mark"
    assert play(6, 4).mark == "spare" and play(10, 10).mark == "double"
    assert Original().mark == "no mark"


def test_the_bonus_balls_are_frames_11_and_12():
    game = play(*[0, 0] * 9)
    assert game.frame == 10
    pins(game, 10)
    assert game.frame == 11 and game.standing == RACK
    pins(game, 10)
    assert game.frame == 12
    pins(game, 10)
    assert game.state == OVER and game.total(0) == 30
    game = play(*[0, 0] * 9, 4, 6)
    assert game.frame == 11 and game.standing == RACK
    pins(game, 3)
    assert game.state == OVER and game.total(0) == 13
    assert play(*[0, 0] * 9, 4, 5).state == OVER


def test_two_players_take_turns():
    game = Original(Rules(2))
    turns = []
    while game.state != OVER:
        turns.append(game.turn)
        pins(game, 10 if game.turn else 2)
    assert turns[:4] == [0, 0, 1, 0] and turns[-3:] == [1, 1, 1]
    assert (game.total(0), game.total(1)) == (40, 300)


@pytest.mark.parametrize("speed", range(1, 8))
def test_the_seven_speeds(speed):
    game = Original(Rules(speed=speed))
    game.roll()
    game.update(SPEEDS[speed - 1] * LAST - 0.02)
    assert game.state == ROLL
    game.update(0.04)
    assert game.state == FALL
    assert list(SPEEDS) == sorted(SPEEDS, reverse=True)


def test_a_touch_while_it_rolls_is_a_foul():
    game = Original()
    game.roll()
    game.update(0.3)
    game.move(1)
    game.move(1)
    game.update(6)
    assert kinds(game).count("foul") == 1
    assert game.sheet.frames == [[0]] and game.standing == RACK


def test_too_much_tilt_ends_in_the_gutter():
    game = Original()
    throw(game, 1, 1, 1, 1)
    assert "gutter" in kinds(game) and game.sheet.frames == [[0]]
    game = Original()
    game.lean(1)                         # held all the way
    game.roll()
    game.update(6)
    assert "gutter" in kinds(game)


def test_the_ball_stays_on_the_lane_before_the_roll():
    game = Original()
    for _ in range(9):
        game.move(-1)
    assert game.start == -EDGE and "edge" in kinds(game)


def strikes(start, *leans):
    found = 0
    for seed in range(300):
        game = Original(seed=seed)
        throw(game, start, *leans)
        found += game.sheet.frames == [[10]]
    return found / 300


def test_a_curve_into_the_pocket_is_the_best_ball():
    """This is what the manual tells the player to do."""
    curve = strikes(2, 0, -1)
    assert curve == pytest.approx(strikes(-2, 0, 1), abs=0.1)
    assert 0.45 < curve < 0.85
    assert 0.02 < strikes(0) < strikes(1) < curve
    assert strikes(3) == 0


def test_every_pin_can_be_hit_alone():
    for pin in RACK:
        ways = []
        for start in range(-EDGE, EDGE + 1):
            game = Original()
            game.standing = frozenset({pin})
            throw(game, start)
            ways.append(game.sheet.frames[0][0])
        assert sum(ways) in (2, 3)


def test_the_same_presses_give_the_same_game():
    ends = []
    for step in (0.01, 0.1):
        game, dice = Original(seed=5), random.Random(5)
        for _ in range(60):
            game.move(dice.choice((-1, 1)))
            game.roll()
            game.lean(dice.choice((-1, 0, 1)))
            game.lean(0)
            for _ in range(round(5 / step)):
                game.update(step)
        ends.append((game.total(0), game.frame, game.state))
    assert ends[0] == ends[1]


# ---- the app ---------------------------------------------------------------
@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.start_original(seed=2)
    return app


def test_play_starts_the_original_unless_another_kind_is_chosen(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.key(pygame.K_RETURN)
    assert app.original and app.game.rules == Rules()
    app.leave_game()
    app.chosen[KIND] = list(main.App.KINDS)[1]
    app.actions()["Play"]()
    assert app.original is None and app.HINT == main.App.HINT


def test_the_options(app):
    app.chosen.update({handheld.BOWLERS: "2", handheld.SPEED: "7"})
    app.start_original()
    assert app.game.rules == Rules(2, 7) and not app.original.counts
    app.key(pygame.K_SPACE)
    run_for(app, 4)
    app.key(pygame.K_SPACE)
    run_for(app, 4)
    assert "Player 2" in app.spoken[-1] or app.game.turn == 0


def test_asking_changes_nothing(app):
    app.key(pygame.K_SPACE)
    run_for(app, 5)
    before = app.game.standing, app.game.total(0)
    for key in "sflg":
        app.key(ord(key))
        assert app.spoken[-1].endswith(".")
    app.key(pygame.K_p)
    run_for(app, 4)
    assert "stand" in app.spoken[-1] or "Pin" in app.spoken[-1]
    assert heard(app, "pin_there")
    assert (app.game.standing, app.game.total(0)) == before
    app.key(pygame.K_F1)
    assert "curve" in app.tip


def test_a_blind_player_can_bowl_well(tmp_path):
    """Curve into the pocket, and then go for the pins that P tells."""
    scores = []
    for seed in range(4):
        app = make_app(tmp_path)
        app.welcoming = False
        app.draw = lambda: pytest.fail("no looking")
        app.start_original(seed=seed)
        at = 0

        def go(place):
            nonlocal at
            while at != place:
                app.key(pygame.K_RIGHT if place > at else pygame.K_LEFT)
                at += 1 if place > at else -1
        while app.game.state != OVER:
            app.played.clear()
            app.key(pygame.K_p)
            run_for(app, 3)
            there = [sound[2] for sound in heard(app, "pin_there")]
            if len(there) == 10:
                go(2)
                app.key(pygame.K_SPACE)
                app.key(pygame.K_a)
                app.key_up(pygame.K_a)
            else:
                go(max(range(-3, 4), key=lambda c: sum(
                    abs(x - c) <= 1 for x in there)))
                app.key(pygame.K_SPACE)
            run_for(app, 6)
        scores.append(app.game.total(0))
    assert min(scores) >= 120 and max(scores) < 300


def test_without_the_added_sounds_only_those_of_the_handheld_are_left(app):
    app.chosen[shell.INDICATORS] = "off"
    made, really = set(), app.sound
    app.sound = lambda name, *a, **k: made.add(name) or really(name, *a, **k)
    said, dice = len(app.spoken), random.Random(1)
    while app.game.state != OVER:
        app.key(dice.choice((pygame.K_LEFT, pygame.K_RIGHT)))
        app.key(pygame.K_SPACE)
        key = dice.choice((pygame.K_a, pygame.K_d, pygame.K_LEFT))
        app.key(key)
        app.key_up(key)
        run_for(app, 6, 0.05)
    assert len(app.spoken) == said
    assert made <= {"rising_tone", "foul_tone", "pin_beep", "fanfare",
                    "over"}
    assert {"rising_tone", "foul_tone", "pin_beep"} <= made


def test_the_end_and_the_high_score(app):
    for _ in range(12):
        app.game.knock = lambda: sorted(RACK)
        app.key(pygame.K_SPACE)
        run_for(app, 6)
        app.draw()
    assert app.spoken[-1] == (
        "Strike! Your score is 300. A new high score! Press Enter for the "
        "menu.")
    app.key(pygame.K_RETURN)
    assert app.page == "Main menu" and app.records == {"original": 300}


def test_the_menu_stops_the_original(app):
    app.key(pygame.K_SPACE)
    run_for(app, 0.5)
    app.key(pygame.K_ESCAPE)
    row = app.game.row
    run_for(app, 2)
    assert app.page == "Game menu" and app.game.row == row
    app.actions()[main.App.AGAIN[0]]()
    assert app.original and app.game.state == READY


def test_every_lesson_plays(app):
    app.leave_game()
    app.open_page(shell.LEARN)
    for item in app.learn_items():
        app.play_item(item)
