# LED Bowling

Ten-pin bowling in the style of the LED handhelds of the late 1970s. Choose
your place, stop the aim, let go at the right power, and hear the ball roll
and the pins fall. You can play it entirely by ear. Sighted players get a
lane, pins and a score sheet made of lights. Both play the same game by the
same rules.

Bowl alone, or take turns with up to four people at one computer.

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

New to the game? Open Practice, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the whole game by ear.

## How to play

1. Choose your place with Left and Right Arrow. Press the Space bar.
2. The aim moves across the lane and back. Press the Space bar to stop it. The
   note with a bell in it, or the yellow 0, is at pin 1.
3. Hold the Space bar. The power climbs. Let go on the note with a bell in it,
   or at the marked light.
4. Listen to the ball and the pins, or watch them. Then roll the second ball
   at the pins that are left. Press P to hear where they are.

The best place to hit is just beside pin 1: one note after the bell, or one
before it.

## Keys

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
| Backspace | The last message again |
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

## Rules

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

## Kinds of games

- **Bowl a game:** the aim moves, and there are no hooks.
- **Simple game:** you move the aim yourself with the arrows, and bumpers keep
  the ball out of the gutters. This is a good first game. It has a high score
  of its own.
- **Two players:** you take turns, frame by frame.
- **Custom game:** one to four players, how the aim moves, hooks, and bumpers.
- **Practice:** a full rack for every ball, or spares. Choose one of twelve
  sets of pins, or all the common ones in turn.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED Bowling`.

- Sounds for blind players: on or off. When off, a game has only the arcade
  sounds and no speech.
- Announcements: full, short or off
- Speakers: stereo or mono. Mono takes the pan away. The notes still tell left
  from right.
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

- `game.py`: the rules, with no sound, picture or keys

- `engine.py`: the steady clock under the rules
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

This is a new game in the style of the late 1970s. It is not connected with
Mattel or any other maker, and contains no part of their programs, manuals or
artwork.
