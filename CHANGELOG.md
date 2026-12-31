# Changelog

The version is in `main.py` and `pyproject.toml`, and a test checks that they
match.

## 1.6.0, 31 December 2026

- Grave, the key above Tab, says the last message again. Backspace still does
  it too.
- Some keys moved, so that your left hand reaches them while your right hand
  is on the arrow keys.
- In the original game, W tells where the ball is, in place of L.
- The old keys still work.

## 1.5.0, 31 December 2026

- **Game controllers are now off until you turn them on.** If you play with a
  controller, turn on Game controllers in Settings. You need the keyboard for
  that once. While it is off, the game does not look for controllers at all.
- The game can look for a new version and install it. Choose Check for updates
  in the main menu. It looks by itself only if you turn that on in Settings.
- If the game stops with an error or does not answer any more, it writes a
  report. You can read it, save it, email it or delete it. Your name, your
  files and other personal information are not in it, and nothing is sent
  until you send it yourself.
- Inside LED Games, the game follows the Settings of LED Games, until you
  change a line in the game itself.
- A problem with a screen reader or a controller no longer ends the game. A
  controller that nobody used can be taken away without stopping the game, and
  one that vibrates too slowly is left alone.
- The game also starts when Windows lists no screen.
- Settings has a new line, Left and right of the pins. Turn it off to hear
  only the numbers of the pins that stand, in all the bowling games.

## 1.4.0, 30 December 2026

- Works with a game controller, in the menus and in the games. The part Game
  controller in the help tells what each button does, and so does Controller
  buttons in the Help menu. The keyboard works as before.
- The controller vibrates with what happens in a game. Controller vibration,
  in Settings, turns that off.

## 1.3.0, 29 December 2026

- Settings has a new line, Game sounds. Three kinds of sound can now each be
  on or off: the opening announcement, the sounds for blind players, and the
  game sounds. Turning one off never changes the other two.

## 1.2.0, 25 December 2026

- The main menu now has Game type, which is original or extended. Play
  starts the original, or the extended game that is chosen in the line after
  Game type. Options has only the options of that type.
- The newer kinds of game are now called the extended games.

## 1.1.0, 25 December 2026

- The game now plays like Mattel's Bowling of 1980. You place the ball, let it
  roll and tilt it into the pocket. It has the same seven speeds, and touching
  a side button during the roll is a foul.
- The sounds and speech for blind players are on. Turn them off in Settings,
  and only the sounds of the original are left.
- Options for speed and more. The original's own choices come first.
- The games of version 1.0.1 are still here. Choose them in Options, under
  Kind of game.

## 1.0.1, 24 December 2026

- Pressing Enter, Space, Right Arrow or Escape during the opening announcement
  now only skips it, and then the main menu speaks. Before, Enter also chose
  the first line of a menu that you had not heard.
- A shorter opening announcement

## 1.0.0, 24 December 2026

The first version. The automatic tests pass, but blind players have not tested
it yet, and their reports are very welcome.

- Ten-pin bowling with regulation scoring, for one to four players
- A moving aim, a power meter, and hooks if you like
- A simple game in which you move the aim and bumpers guard the gutters
- The same note for a pin and for the aim that hits it
- Practice with a full rack or twelve sets of spares
- Speech through JAWS, NVDA, other screen readers or Windows
- Stereo or mono, with a note for every place across the lane
- Practice, sound lessons and a sound quiz
- An opening announcement and the script that makes it
- A Windows installer
- Open source under the MIT License
