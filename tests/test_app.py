"""Keys, sounds and words of LED Bowling."""
import random

import pygame
import pytest
from helpers import heard, make_app, run_for

import main
from game import (AIM, AIMS, OVER, POWER, READY, ROLL, SHOW, STAND, Rules)
from pins import PINS, RACK


@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.start(Rules(sweep=0.0), seed=1)
    return app


def press(app, *keys):
    for key in keys:
        app.key(key)
        app.key_up(key)


def throw(app, seconds=1.0):
    """Go on from any part to the throw."""
    while app.game.state in (STAND, AIM):
        press(app, pygame.K_SPACE)
    app.key(pygame.K_SPACE)
    run_for(app, seconds)
    app.key_up(pygame.K_SPACE)


def end_ball(app):
    while app.game.state not in (STAND, OVER):
        app.update(0.01)
    run_for(app, 0.3)


def test_a_ball_by_keyboard(app):
    assert "Frame 1." in app.spoken[-1]
    press(app, pygame.K_RIGHT)
    assert app.game.player.stand == 1
    assert heard(app, "stand") == [("aim", "stand", 1)]
    press(app, pygame.K_SPACE, pygame.K_LEFT)
    assert app.game.state == AIM and app.game.aim == -1
    assert [a[2] for a in heard(app, "aim")] == [0.0, -0.6]
    press(app, pygame.K_SPACE)
    assert app.game.state == READY
    app.key(pygame.K_SPACE)
    run_for(app, 0.98)
    assert app.game.state == POWER and app.game.power == 7
    assert heard(app, "meter")[-1] == ("aim", "meter", 7, True)
    app.key_up(pygame.K_SPACE)
    assert app.game.state == ROLL and "right power" in app.message
    end_ball(app)
    down = 10 - len(app.game.standing) if not app.game.first_ball else 10
    assert len(heard(app, "pin")) == down > 5
    assert "Second ball" in app.spoken[-1] or "Strike!" in app.spoken[-1]


def test_one_press_of_space_does_only_one_thing(app):
    app.key(pygame.K_SPACE)
    run_for(app, 2)
    assert app.game.state == AIM
    app.key_up(pygame.K_SPACE)
    assert app.game.state == AIM


def test_down_goes_back_and_stopping_keeps_the_ball(app):
    press(app, pygame.K_SPACE, pygame.K_SPACE, pygame.K_DOWN)
    assert app.game.state == STAND
    press(app, pygame.K_SPACE, pygame.K_SPACE)
    app.key(pygame.K_SPACE)
    app.handle(pygame.event.Event(pygame.WINDOWFOCUSLOST))
    assert app.page == "Game menu" and app.game.state == READY
    app.key_up(pygame.K_SPACE)
    assert app.game.player.count.balls == 0
    app.key(pygame.K_ESCAPE)
    throw(app)
    assert app.game.player.count.balls == 1


def test_a_moving_aim_stops_while_the_game_menu_is_open(app):
    app.start(Rules(), seed=1)
    press(app, pygame.K_SPACE)
    run_for(app, 0.6)
    app.key(pygame.K_ESCAPE)
    aim = app.game.aim
    run_for(app, 3)
    assert app.game.aim == aim


def test_hooks_by_key(app):
    app.start(Rules(sweep=0.0, hook=True), seed=1)
    throw(app)
    press(app, pygame.K_a, pygame.K_a, pygame.K_d)
    assert app.game.roll.hook == -1
    assert [h[2] for h in heard(app, "hook")] == [-1, -1, 1]


def test_asking_never_changes_the_game(app):
    g = app.game
    for ball in (10, 7, 3, 4):
        g.player.sheet.add(ball)
    g.standing, g.first_ball = frozenset({6, 7, 10}), False
    for key, words in (
            (pygame.K_s, "38 points, frame 3."),
            (pygame.K_f, "Frame 1: strike, total 20. Frame 2: 7, spare, "
                         "total 34. Frame 3: 4."),
            (pygame.K_g, "38 points, frame 3. Pin 6, at 3 right. Pin 7, at "
                         "5 left. Pin 10, at 5 right. You stand at the "
                         "middle."),
            (pygame.K_k, "0 balls")):
        before = app.board_view()
        app.key(key)
        assert app.spoken[-1].startswith(words)
        assert app.board_view() == before


# ---- sound tells what the picture tells ----------------------------------
def test_p_plays_the_standing_pins_and_then_names_them(app):
    app.game.standing = frozenset({3, 10})
    app.played.clear()
    press(app, pygame.K_p)
    run_for(app, 1)
    assert heard(app, "pin_there") == [
        ("aim", "pin_there", PINS[3][0], 1),
        ("aim", "pin_there", PINS[10][0], 3)]
    assert app.spoken[-1] == "Pin 3, at 2 right. Pin 10, at 5 right."
    assert app.game.state == STAND


def test_a_pin_and_its_aim_have_nearly_the_same_note():
    from sounds import note
    for pin, (x, _) in PINS.items():
        aim = main.pin_aim(pin) * main.AIM_WIDTH
        assert abs(note(aim) / note(x) - 1) < 0.06, pin


def test_every_aim_place_and_pin_differs_in_mono(app):
    app.chosen["Speakers"] = "mono"
    app.game.state, played = AIM, []
    really = app.sound

    def listen(name, *details, **how):
        played.append((name, details, how.get("side", 0)))
        return really(name, *details, **how)
    app.sound = listen
    for aim in range(-AIMS, AIMS + 1):
        app.on_aim(aim)
    made = {pygame.sndarray.array(really(name, *details)).tobytes()
            for name, details, _ in played}
    assert len(made) == 2 * AIMS + 1
    assert all(side == 0 for *_, side in played)      # no slow ticks


def test_the_ball_is_heard_where_it_rolls(app):
    app.game.player.stand = -3
    press(app, pygame.K_SPACE)
    press(app, *[pygame.K_RIGHT] * 5)
    throw(app)
    end_ball(app)
    notes = [r[3] for r in heard(app, "roll")]
    assert len(notes) == 11 and notes == sorted(notes)
    assert notes[0] < -2 and notes[-1] > 2


def test_pins_that_fall_together_are_all_heard(app):
    app.on_pin(1)
    app.on_pin(2)
    app.on_pin(3)
    assert len({p[0] for p in heard(app, "pin")}) == 3


def bowl_by_ear(app):
    """Play a whole game with nothing but the sounds and the words."""
    first, wanted, asked = True, 1, 0
    for _ in range(200000):
        g = app.game
        if g.state == OVER:
            break
        if g.state == STAND:
            app.played.clear()
            press(app, pygame.K_p)
            run_for(app, 3)
            left = [p[2] for p in heard(app, "pin_there")]
            first = len(left) == 10
            wanted = 0.6 if first else sum(left) / len(left)
            app.played.clear()
            press(app, pygame.K_SPACE)
            asked += 1
        elif g.state == AIM:
            app.update(0.01)
            now = heard(app, "aim")
            if now and abs(now[-1][2] - wanted) < 0.31:
                press(app, pygame.K_SPACE)
        elif g.state == READY:
            app.key(pygame.K_SPACE)
        elif g.state == POWER:
            app.update(0.01)
            if heard(app, "meter")[-1][3]:           # the bell
                app.key_up(pygame.K_SPACE)
        else:
            app.update(0.01)
    return app.game.player.sheet.score


def test_a_good_game_can_be_bowled_by_ear_alone(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.draw = lambda: pytest.fail("no looking")
    app.start(Rules(), seed=3)
    assert bowl_by_ear(app) >= 150


def test_sounds_and_speech_never_change_the_game(tmp_path):
    logs = []
    for choices in ({}, {"Speakers": "mono", "Announcements": "short"},
                    {"Sounds for blind players": "off"}):
        app = make_app(tmp_path)
        app.chosen.update(choices)
        app.welcoming, log, dice = False, [], random.Random(5)
        app.start(Rules(hook=True), seed=9)
        for _ in range(500):
            press(app, dice.choice((pygame.K_LEFT, pygame.K_RIGHT,
                                    pygame.K_SPACE, pygame.K_SPACE,
                                    pygame.K_p, pygame.K_a)))
            run_for(app, 0.2)
            log.append(app.board_view())
        logs.append(log)
    assert logs[0] == logs[1] == logs[2]


# ---- words and pages -----------------------------------------------------
def test_results_come_after_the_pins(app):
    for down, words in ((RACK, "Strike! Frame 2."),
                        (frozenset(), "0 pins down. Second ball. All ten "
                                      "pins stand.")):
        app.start(Rules(sweep=0.0), seed=1)
        app.game.state = SHOW
        app.game.timer = 0.5
        app.game.fallen, app.game.standing = list(down), RACK - down
        app.game.player.sheet.add(len(down))
        app.on_ball(len(down), len(down) == 10, False, False)
        before = len(app.spoken)
        run_for(app, 0.4)
        assert len(app.spoken) == before
        run_for(app, 0.4)
        assert app.spoken[-1] == words


def test_the_end_of_a_game_and_the_high_score(app):
    app.start(Rules(sweep=0.0), "", "standard", seed=1)
    g = app.game
    for ball in [9, 0] * 9 + [9]:
        g.player.sheet.add(ball)
    g.standing, g.first_ball = frozenset({7}), False
    press(app, pygame.K_SPACE, *[pygame.K_RIGHT] * 4)
    throw(app)
    end_ball(app)
    run_for(app, 1)
    assert app.spoken[-1] == (
        "0 pins down. Game over. Your score is 90. A new high score! Press "
        "Enter for the menu.")
    assert app.records == {"standard": 90}
    app.draw()
    press(app, pygame.K_RETURN)
    assert app.page == "Main menu"


def test_the_winner_of_two_players(app):
    for scores, words in (((9, 5), "Player 1 wins!"),
                          ((5, 5), "A tie between players 1 and 2.")):
        app.start(Rules(2), seed=1)
        for player, score in zip(app.game.players, scores):
            player.sheet.add(score)
        app.game.state = OVER
        app.on_game_over()
        run_for(app, 1.2)
        assert words in app.spoken[-1]


def test_two_players_are_told_whose_turn_it_is(app):
    app.start(Rules(2, sweep=0.0), seed=1)
    assert "Player 1. Frame 1." in app.spoken[-1]
    app.game.turn = 1
    app.go_on()
    assert "Player 2. Frame 1." in app.go_on_text()


ALL_GAMES = [*main.App.GAMES[main.EXTENDED], *main.App.PAGES[main.DRILLS]]


def test_every_kind_of_game_starts_and_draws(app):
    for line in ALL_GAMES:
        if line in app.actions():
            app.leave_game()
            app.actions()[line]()
            assert app.page == "game", line
            app.draw()
            throw(app)
            app.draw()
            end_ball(app)
            app.draw()


def test_every_set_of_pins_can_be_practiced(app):
    for name, leave in main.LEAVES.items():
        app.chosen["Pins to practice"] = name
        app.actions()["Spares"]()
        assert app.game.standing == frozenset(leave or main.COMMON[0])


# ---- left and right of the pins ------------------------------------------
@pytest.mark.parametrize("kind", ["original", "extended"])
def test_the_places_of_the_pins_can_be_turned_off(app, kind):
    app.set_option("Game type", kind)
    app.page, app.choice = "Main menu", 0
    app.key(pygame.K_RETURN)
    app.game.standing = {1, 7, 9}

    def words():
        app.key(pygame.K_p)
        run_for(app, 3)
        return app.spoken[-1]
    assert "left" in words() and "right" in words()
    app.set_option("Left and right of the pins", "off")
    assert words() == "3 pins stand: 1, 7, 9."
    app.game.standing = {10}
    assert words() == "1 pin stands: 10."
    app.game.standing = {4, 5, 7, 8}
    assert words() == "4 pins stand: 4, 5, 7, 8."
