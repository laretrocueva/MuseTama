import tempfile
import unittest
from pathlib import Path

from musetama.game import MuseTamaGame


def grown_game(**kwargs):
    """Mascota ya eclosionada para probar las acciones."""
    kwargs.setdefault("age_seconds", 3600)
    return MuseTamaGame(**kwargs)


class TestActions(unittest.TestCase):
    def test_feed_increases_hunger(self):
        game = grown_game(hunger=40)
        game.feed()
        self.assertGreater(game.hunger, 40)

    def test_play_increases_happiness_and_costs_energy(self):
        game = grown_game(happiness=40, energy=80)
        game.play()
        self.assertGreater(game.happiness, 40)
        self.assertLess(game.energy, 80)

    def test_clean_increases_hygiene(self):
        game = grown_game(hygiene=30)
        game.clean()
        self.assertGreater(game.hygiene, 30)

    def test_sleep_toggle_and_no_actions_while_sleeping(self):
        game = grown_game(hunger=50)
        game.toggle_sleep()
        self.assertTrue(game.sleeping)
        game.feed()  # dormido no come
        self.assertEqual(game.hunger, 50)
        game.toggle_sleep()
        self.assertFalse(game.sleeping)

    def test_stats_stay_within_0_100(self):
        game = grown_game(hunger=99, happiness=99, energy=2, hygiene=99)
        for _ in range(10):
            game.feed()
            game.clean()
        game.tick(100 * 3600)  # mucho tiempo despierto
        for value in (game.hunger, game.happiness, game.energy, game.hygiene):
            self.assertGreaterEqual(value, 0)
            self.assertLessEqual(value, 100)


class TestEvolutionAndTime(unittest.TestCase):
    def test_evolution_stages(self):
        game = MuseTamaGame()
        self.assertEqual(game.stage, "huevo")
        game.tick(3 * 60)
        self.assertEqual(game.stage, "bebé")
        game.tick(2 * 3600)
        self.assertEqual(game.stage, "niño")
        game.tick(30 * 3600)
        self.assertEqual(game.stage, "adulto")

    def test_time_passes_and_stats_decay(self):
        game = grown_game(hunger=80, energy=80)
        game.tick(3600)
        self.assertLess(game.hunger, 80)
        self.assertLess(game.energy, 80)
        self.assertGreater(game.age_seconds, 3600)

    def test_sleeping_recovers_energy(self):
        game = grown_game(energy=40, sleeping=True)
        game.tick(3600)
        self.assertGreater(game.energy, 40)

    def test_offline_progress_on_load(self):
        data = grown_game(hunger=80).to_dict()
        loaded = MuseTamaGame.from_dict(
            data, now=data["last_saved_at"] + 5 * 3600)
        self.assertLess(loaded.hunger, 80)
        self.assertGreater(loaded.age_seconds, 3600)


class TestSaveLoad(unittest.TestCase):
    def test_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "save.json"
            game = grown_game(name="Pixel", hunger=55)
            game.save(path)
            loaded = MuseTamaGame.load(path)
            self.assertEqual(loaded.name, "Pixel")
            self.assertAlmostEqual(loaded.hunger, 55, delta=1)

    def test_missing_save_creates_new_pet(self):
        with tempfile.TemporaryDirectory() as tmp:
            loaded = MuseTamaGame.load(Path(tmp) / "nope.json")
            self.assertEqual(loaded.name, "MuseTama")
            self.assertEqual(loaded.stage, "huevo")


if __name__ == "__main__":
    unittest.main()
