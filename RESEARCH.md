# Research

The game that Play starts is Mattel's Bowling of 1980. This says what is known
about it, how it was found, and what is a guess.

## Sources

Read on 24 and 25 December 2026:

- **Manual:** [Internet
  Archive](https://archive.org/details/manuals-handheld-games-Mattel-Bowling)
- **Video:** [YouTube,
  7sdyktRtmRA](https://www.youtube.com/watch?v=7sdyktRtmRA), used for the roll
  and the sound of the pins
- [Handheld Empire's list of Mattel
  games](https://handheldempire.com/manufacturer.jsp?manufacturer=40)

## How it plays

| Fact | Finding | Source |
|---|---|---|
| Lights | 10 pins, the ball, and a small display | manual, video |
| Before the roll | the two side buttons move the ball; let go, and it rolls | manual |
| Curve | tilt the game; too much, and the ball is in the gutter | manual |
| Foul | touching a side button during the roll; the ball is wasted, with a falling tone | manual |
| Best ball | a curve into the pocket between pin 1 and one behind it | manual |
| Speeds | 7 | manual |
| Score | real bowling; bonus balls are frames 11 and 12 | manual |
| The ball in the video | a row in about 0.09 s; the owner does not say at which speed | video |
| Pins | fall one after the other, with about 3531 Hz | video |

## Guesses

- The time of each of the seven speeds. The one in the video is number 5 here.
- How many places the ball can start from. Here there are seven.
- How the pins knock each other down. A falling pin may knock down the ones
  behind it, and most often after a curve into the pocket.
- The notes of the other sounds

## Not in the original

- A and D take the place of tilting the handheld.
- The sounds that tell a blind player what the lights show, and all speech.
  One setting turns them off.

## The new kinds of game

They are not from any handheld. These are their own ideas:

- Seven places, a moving aim with thirteen steps, and a power meter
- Notes that tie the aim, the ball and the pins together
- The model of the ball and the pins
- Hooks, bumpers and an aim that you can move yourself
- Up to four players, a full rack practice and twelve sets of spares
- The colours, shapes, layout and every sound

## Where everything here comes from

- **Rules, drawing and words:** written for this game.
- **Sounds:** made from arithmetic by `sounds.py` and `waves.py`. There are no
  recordings of any device, and no music.
- **Voice in the opening announcement:** the speech that comes with Windows.
- **Code for menus, speech and sound:** adapted from LED Baseball and LED
  Football, by the same author, under the MIT License.
- **Icon:** drawn by `picture.py`.

No program, picture or recording of the handheld is in this game. Its sounds
are made again from arithmetic. The manual and the videos were only used to
learn how it plays.
