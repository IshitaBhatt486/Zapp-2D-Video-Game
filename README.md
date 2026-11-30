<p align="center">
  <picture>
    <source srcset="media/banner.webp" type="image/webp">
    <img src="media/banner.gif" alt="A paper spaceship zaps an alien beside the hand-lettered title zapp!!" width="960">
  </picture>
</p>

# zapp!!
<!-- stats:start --><!-- stats:end -->

A retro space shooter in Python and Pygame. Clear twelve waves, beat three motherships, keep your ship in one piece.

![A wave of pixel aliens, then a mothership fight](media/gameplay.gif)

**Windows download:** [`Zapp.exe`](../../releases/latest) from the latest release. Nothing to install.

## Features

- Pixel-art-inspired player, enemies, and boss
- Animated pixel explosions, spark bursts, shock rings, and screen shake
- Looping background music, plus retro sound effects
- Start menu, pause menu, HUD, and persistent local high score
- Enemy formations, enemy projectiles, player lives, and temporary triple-shot power-up
- A mothership every fourth wave, with a health bar and three-way shots; beat the third to win
- The same speed at every frame rate
- Increasing enemy count and difficulty as the waves progress
- Vector-style fallbacks if sprite files are missing
- Press `M` to toggle background music; music pauses while the game is paused

## Run from source

```bash
python -m pip install -r requirements.txt
python main.py
```

Needs Python 3.10 or newer.

## Controls

- Move: `A` / `D` or Left / Right arrows
- Fire: hold `Space`
- Pause / resume: `Esc`
- Toggle background music: `M`
- Start / restart: `Enter`

## Project structure

- `main.py` — game loop, states, wave progression, collision handling, and score persistence
- `settings.py` — dimensions, colors, movement values, and paths
- `entities.py` — player, bullets, enemies, mothership boss, and power-up
- `effects.py` — explosions, shock rings, pixel particles, and sparks
- `audio.py` — sound-effect loading and background-music controls
- `ui.py` — starfield, HUD, boss health bar, and menus
- `assets/` — sprite PNGs and WAV sound/music assets

Run from source, the best score is saved in `highscore.json` here. The `.exe` saves it in `%LOCALAPPDATA%\zapp`.

## Tests

```bash
python -m pytest tests          # 13 tests
python benchmarks/motion.py     # enemy speed at 30 to 144 FPS
```

## Results

![Enemy speed error at five frame rates, first release against now](benchmarks/motion.png)

In the first release, positions were rounded every frame, so enemies ran 18% too fast at 60 FPS and would not have moved at all at 120. Positions are now exact and the error is 0%. **Lesson:** round when drawing, never when simulating.

| Frame time (870 frames, laptop) | p50 | p95 | p99 | Over 16.7 ms |
|---|---|---|---|---|
| Update and draw | 0.9 ms | 1.7 ms | 2.1 ms | 0% |

## Problems solved

| What went wrong | How it was found | Fix | Effect |
|---|---|---|---|
| Positions were rounded every picture: 0.85 px became 1, and 0.4 px became 0 | Measuring the speed at five frame rates | Keep the exact position and round only for drawing | 18% too fast at 60 FPS, standing still at 120 → **0% error** |

The formulas are explained in [the maths](docs/math.md).

## Licence

Open source under the [MIT Licence](LICENSE).
