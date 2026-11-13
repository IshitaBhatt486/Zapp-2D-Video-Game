"""Do enemies move at the speed the game asks for? Runs the real update loop at several refresh rates.

    python benchmarks/motion.py                 this version
    python benchmarks/motion.py path/to/other   another checkout, for a before/after comparison
"""
import json
import os
import random
import sys
import time
from pathlib import Path

os.environ.update(SDL_VIDEODRIVER="dummy", SDL_AUDIODRIVER="dummy")
ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]).resolve()
sys.path.insert(0, str(ROOT))
os.chdir(ROOT)
import types  # noqa: E402

# Load main.py up to its event loop: the first release started playing as soon as it was imported.
game = types.ModuleType("game")
game.__file__ = str(ROOT / "main.py")
exec((ROOT / "main.py").read_text(encoding="utf-8").split("\nrunning = True")[0], game.__dict__)


def speed_error(fps, seconds=1.5):
    """Percent difference between distance travelled and speed x time, for the first wave."""
    random.seed(1)
    game.game = state = game.reset_game()
    first, frames, frame_ms = state["enemies"][0], int(fps * seconds), []
    start, expected = getattr(first, "x", first.rect.x), (45 + 6) * seconds
    for _ in range(frames):
        state["enemy_shot_timer"] = 9  # nobody shoots, so nothing but movement changes
        began = time.perf_counter()
        game.update_playing(1 / fps)
        frame_ms.append((time.perf_counter() - began) * 1000)
    travelled = abs(getattr(first, "x", first.rect.x) - start)
    return {"fps": fps, "speed_error_pct": round(100 * (travelled / expected - 1), 1),
            "update_p99_ms": round(sorted(frame_ms)[int(len(frame_ms) * 0.99)], 3)}


print(json.dumps([speed_error(fps) for fps in (30, 60, 90, 120, 144)]))
