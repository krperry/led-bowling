# LED Bowling

Mattel's Bowling of 1980, made again for blind and sighted players. You can
play it entirely by ear. Sighted players get a lane made of lights. Both play
the same game by the same rules.

Put the ball in its place, let it roll, and tilt it into the pocket.

Play starts the original. To play the newer games, set Game type in the main
menu to extended.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-bowling/releases/latest) and run it.
You do not need Python or an administrator password. The installer is not
signed, so Windows may warn about it.

To run from the source code instead, install [uv](https://docs.astral.sh/uv/)
and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the whole game by ear.

## How to play

Left and Right Arrow are the two side buttons. They move the ball to one of 7
columns. Each has a note, low on the left and high on the right. The one in
the middle has a bell in it. Press Space to let the ball roll.

Hold A to tilt the game to the left, or D to the right. A short press moves
the ball one column. If you hold the key too long, the ball falls into the
gutter.

Don't touch Left or Right Arrow while the ball rolls. That is a foul, and the
ball is wasted.

The best way to a strike is to curve into the pocket: the column just left or
right of the middle, from the outside. For example, start 2 to the right and
press A once.

You hear a short beep for each pin that falls, and rising tones for a strike.
P plays the pins that stand and tells them.

The score is that of real bowling. A strike counts 10 and the next two balls,
and a spare 10 and the next ball. As on the handheld, the points of a strike
or spare come when those balls are rolled. The bonus balls after the tenth
frame are called frames 11 and 12.

To ask: S for the score, F for every frame, W for the ball, P for the pins,
and G for everything.

| Key | What it does |
|---|---|
| Left and Right Arrow | Move the ball before the roll. During the roll they are a foul. |
| Space bar | Let the ball roll |
| A and D | Tilt to the left or right |
| P | The pins that stand, as notes and in words |
| S | Score |
| F | Every frame |
| W | Where the ball is |
| G | Everything about the game |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

## Choose a game

The main menu has these lines, in this order:

1. **Play** starts the chosen game at once.
2. **Game type** is original or extended. Original is the game of the
   handheld. Extended has the newer games.
3. **Extended game** chooses one of the newer games. This line is there only
   when Game type is extended.
4. **Options** has the options of that type.
5. **High scores**, **Settings** and **Help** come last.

The game remembers what you chose, also the next time you start it.

## Options of the original

- **Ball speed:** 1, 2, 3, 4, 5, 6 or 7
- **Bowlers:** 1 or 2

Games for one player count for the high scores, with any of these choices.

The sounds and speech for blind players are on at first. Turn them off in
Settings, under Sounds for blind players, and only the sounds of the handheld
are left.

[RESEARCH.md](RESEARCH.md) says how the original was studied and what is not
known.

## How to play the extended games

Set Game type to extended, and choose one under Extended game. Their practice
is in Options, under Practice.

1. Choose your place with Left and Right Arrow. Press the Space bar.
2. The aim moves across the lane and back. Press the Space bar to stop it. The
   note with a bell in it, or the yellow 0, is at pin 1.
3. Hold the Space bar. The power climbs. Let go on the note with a bell in it,
   or at the marked light.
4. Listen to the ball and the pins, or watch them. Then roll the second ball
   at the pins that are left. Press P to hear where they are.

The best place to hit is just beside pin 1: one note after the bell, or one
before it.

## Keys of the extended games

| Key | What it does |
|---|---|
| Left and Right Arrow | Choose your place. In a simple game, move the aim too. |
| Space bar | Go on. Stop the aim. Then hold it for the power and let go to throw. |
| Down Arrow | Go back, while the ball is still in your hand |
| A and D | Bend the ball to the left or right early in its roll, if hooks are on |
| P | The pins that stand: a note for each, then the words |
| S | Score |
| F | Every frame of your score sheet |
| G | Everything: score, pins, your place and what to do |
| K | Numbers: balls, strikes, spares and gutter balls |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

The question keys never change the game.

## Where the pins are

    7   8   9   10
      4   5   6
        2   3
          1

You stand at the bottom. Pin 1 is nearest to you. These are the aims that
point at each pin:

| Pin | Aim |
|---|---|
| 1 and 5 | The middle |
| 2 and 8 | 2 left |
| 3 and 9 | 2 right |
| 4 | 3 left |
| 6 | 3 right |
| 7 | 5 left |
| 10 | 5 right |

An aim at 6, on either side, ends in the gutter.

## Rules of the extended games

- The scoring is that of regulation ten-pin bowling. A game has ten frames,
  with up to two balls each.
- A strike is all ten pins with the first ball. It counts 10 and the next two
  balls.
- A spare is the rest with the second ball. It counts 10 and the next ball.
- A strike or a spare in the tenth frame gives you extra balls, up to three in
  all. A perfect game is 300.
- The power has ten lights, and the seventh is right. Every ball strays a tiny
  bit. The farther the power is from right, the more it strays. More power
  also makes the pins fly harder.
- A hook has up to three presses. It works until the ball is halfway, and
  bends the ball in the second half.
- There is no hurry. The game waits for you before every ball.

## The extended games

- **Bowl a game:** the aim moves, and there are no hooks.
- **Simple game:** you move the aim yourself with the arrows, and bumpers keep
  the ball out of the gutters. This is a good first game. It has a high score
  of its own.
- **Two players:** you take turns, frame by frame.
- **Custom game:** one to four players, how the aim moves, hooks, and bumpers.
- **Practice:** a full rack for every ball, or spares. Choose one of twelve
  sets of pins, or all the common ones in turn.

## Options of the extended games

The Custom game uses these, and practice uses The aim. The other games have
settings of their own.

- **Players:** 1, 2, 3 or 4. At first 1.
- **The aim:** moves slowly; moves; moves fast; you move it with the arrows.
  At first moves.
- **Hooks:** on at first
- **Bumpers instead of gutters:** off at first
- **Practice:** Full rack; Spares; Practice guide.
- **Pins to practice**, in Practice: the pins for Spares.

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### The original game

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | Move the ball before the roll. During the roll they are a foul. |
| A | Let the ball roll. |
| B | Where the ball is. |
| X | The pins that stand, as notes and in words. |
| Y | Every frame. |
| Left bumper | To the left. |
| Right bumper | To the right. |
| Left trigger | Everything about the game. |
| Right trigger | Score. |

### The extended games

| Control | What it does |
| --- | --- |
| Directional pad or left stick, left and right | Choose your place. In a simple game, move the aim too. |
| Directional pad or left stick, down | Go back, while the ball is still in your hand. |
| A | Go on. Stop the aim. Then hold it for the power and let go to throw. |
| B | Go back, while the ball is still in your hand. |
| X | The pins that stand: a note for each, then the words. |
| Y | Every frame of your score sheet. |
| Left bumper | To the left. |
| Right bumper | To the right. |
| Left trigger | Everything: score, pins, your place and what to do. |
| Right trigger | Score. |
| Right stick, up and down | Choose one of these, and press the stick to do it: Numbers: balls, strikes, spares and gutter balls. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED Bowling`.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech.
- Game sounds: on or off. These are all the other sounds in a game. When off,
  the sounds for blind players and the opening announcement do not change.
- Announcements: full, short or off
- Speakers: stereo or mono. Mono takes the pan away. The notes still tell left
  from right.
- Left and right of the pins: on or off. When on, you hear where the last
  three pins are, such as "Pin 10, at 5 right". When off, you hear only their
  numbers, such as "3 pins stand: 1, 7, 9". It counts for the original and
  for the extended games.
- Sound delay: makes up for headphones that play late. Wireless ones often do.
  The game then uses the aim and the power that you heard when you pressed.
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works, but is never needed. Leaving the window stops
the game. When you go on, three ticks count you in.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them:

    uv run make_announcement.py

That uses Windows speech. To use a better voice, record the words and the last
line as two 16-bit WAV files:

    uv run make_announcement.py --voice words.wav --call shout.wav

The other sounds in it are made by `sounds.py`. There is no music. If the file
is missing, the game's own speech welcomes you.

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDBowlingSetup-<version>.exe` with Inno Setup 6. The installer
needs no administrator password, and players do not need Python. If Inno Setup
is not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

This runs the tests, builds the installer, and publishes it on GitHub with the
changelog's part as the notes. You need the [GitHub command
line](https://cli.github.com/).

## Files

- `classic.py`: the rules of the original, with no sound, picture or keys
- `handheld.py`: the keys, words and sounds of the original
- `original.py`: starts the original or an extended game
- `game.py`: the rules of the extended games

- `engine.py`: the steady clock under the rules
- `gamemenu.py`: the main menu, with the games and their options
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: this game's keys, words and use of sounds
- `shell.py`: menus, speech, settings and the window
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `picture.py` and `panel.py`: the drawing
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Bowling is open source under the [MIT License](LICENSE). It is by Ken
Perry and builds on [LED Baseball](https://github.com/krperry/led-baseball)
and [LED Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a fan-made game. It is not connected with Mattel, and contains no part
of its programs, manuals, recordings or artwork.
