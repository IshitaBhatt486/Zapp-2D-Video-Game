"""Game-rule tests. They run without a window or speakers: python -m pytest"""
import os
import random
import sys
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pygame
import pytest

import main
from entities import Boss, Bullet, Enemy, Player, PowerUp
from settings import *


@pytest.fixture(autouse=True)
def fresh_game(tmp_path, monkeypatch):
    random.seed(1)
    monkeypatch.setattr(main, "SAVE_FILE", tmp_path / "scores" / "highscore.json")
    monkeypatch.setattr(main, "best_score", 0)
    main.game = main.reset_game()
    main.state = "playing"


def hit(target):
    return Bullet(*target.rect.center, 0)


def test_boss_appears_every_fourth_wave():
    for wave in range(1, 13):
        main.configure_wave(main.game, wave)
        assert (main.game["boss"] is not None) == (wave % BOSS_EVERY_WAVES == 0)


def test_formation_grows_but_stays_on_screen():
    assert len(main.make_enemies(1)) == 21
    for wave in range(1, 40):
        enemies = main.make_enemies(wave)
        assert len(enemies) <= 50
        assert all(0 <= e.rect.left and e.rect.right <= WIDTH for e in enemies)


@pytest.mark.parametrize("fps", [30, 60, 144])
def test_enemy_speed_does_not_depend_on_frame_rate(fps):
    main.game["enemy_shot_timer"] = 99
    start = main.game["enemies"][0].x
    for _ in range(fps):
        main.update_playing(1 / fps)
    assert main.game["enemies"][0].x - start == pytest.approx(45 + 6, abs=0.5)


def test_shot_destroys_enemy_and_scores():
    main.game["bullets"] = [hit(main.game["enemies"][0])]
    main.update_playing(0.0)
    assert len(main.game["enemies"]) == 20
    assert main.game["score"] == 10


def test_clearing_a_wave_starts_the_next():
    main.game["enemies"] = main.game["enemies"][:1]
    main.game["bullets"] = [hit(main.game["enemies"][0])]
    main.update_playing(0.0)
    assert main.game["wave"] == 2 and main.state == "playing"


def test_third_mothership_wins_the_game():
    main.game["wave"] = FINAL_WAVE
    main.configure_wave(main.game, FINAL_WAVE)
    main.game["boss"].health = 1
    main.game["bullets"] = [hit(main.game["boss"])]
    main.update_playing(0.0)
    assert main.state == "won"
    assert main.game["score"] == 25 * 12 + 500 * 12


def test_player_loses_a_life_then_is_briefly_safe():
    player = main.game["player"]
    main.game["enemy_bullets"] = [hit(player), hit(player)]
    main.update_playing(0.0)
    assert player.lives == PLAYER_LIVES - 1 and player.invulnerable > 0
    main.update_playing(0.0)
    assert player.lives == PLAYER_LIVES - 1


def test_last_life_ends_the_game():
    main.game["player"].lives = 1
    main.game["enemy_bullets"] = [hit(main.game["player"])]
    main.update_playing(0.0)
    assert main.state == "lost"


def test_power_up_gives_triple_shot():
    player = main.game["player"]
    main.game["powerups"] = [PowerUp(*player.rect.center)]
    main.update_playing(0.0)
    assert main.game["power_timer"] == 8.0
    assert len(player.shoot(True)) == 3 and len(player.shoot(False)) == 1


def test_high_score_round_trip_and_damaged_file():
    main.save_best(1234)
    assert main.load_best() == 1234
    main.SAVE_FILE.write_text("not json")
    assert main.load_best() == 0


def test_boss_fires_three_ways_and_stays_on_screen():
    boss = Boss(4)
    assert sorted(b.velocity_x for b in boss.shots()) == [-115, 0, 115]
    for _ in range(2000):
        boss.update(1 / 60)
        assert -5 <= boss.rect.left and boss.rect.right <= WIDTH + 5
