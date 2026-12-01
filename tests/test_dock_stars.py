"""Dock cards: count gold (limit-broken) stars and mark a ship max-limit-broken only when gold = star_max.

Fixtures are the star row of real dock cards (x - 8, y + 180, x + 152, y + 216) from a live EN dock
(29/11-30/11/2026); the star row looks the same on every server. Names give the expected count:
gold stars "of" the ship's star_max.
"""
import unittest
from pathlib import Path

import numpy as np

from module.base.utils import load_image
from module.runtime.mind_recognition import STAR_COLUMNS, STAR_ROW, card_stars, ship_star_max

FIXTURES = Path(__file__).parent / 'fixtures' / 'dock_stars'
X, Y = 400, 200


def card(name):
    image = np.zeros((720, 1280, 3), dtype=np.uint8)
    strip = load_image(str(FIXTURES / f'{name}.png'))
    image[Y + STAR_ROW[0]:Y + STAR_ROW[1], X + STAR_COLUMNS[0]:X + STAR_COLUMNS[1]] = strip
    return image


class CardStarsTest(unittest.TestCase):
    def test_gold_stars_are_counted(self):
        for name, stars in [('laffey_ii_6of6', 6), ('hindenburg_5of6', 5), ('universal_bulin_4of4', 4),
                            ('lopiniatre_2of5', 2), ('urakaze_2of5', 2)]:
            with self.subTest(card=name):
                self.assertEqual(card_stars(card(name), X, Y), stars)

    def test_gold_frame_ornament_is_not_a_star(self):
        # the gold ornament left of the first star sits ~30 px away, not at star spacing
        self.assertEqual(card_stars(card('anchorage_6of6_frame_ornament'), X, Y), 6)

    def test_star_row_outside_the_screen_is_unknown(self):
        image = card('laffey_ii_6of6')
        self.assertIsNone(card_stars(image, X, 720 - STAR_ROW[1] + 1))
        self.assertIsNone(card_stars(np.zeros((720, 1280, 3), dtype=np.uint8), X, Y))

    def test_star_max_from_ship_data(self):
        self.assertEqual(ship_star_max(10151), 6)    # Laffey II
        self.assertEqual(ship_star_max(10000), 4)    # Universal Bulin
        self.assertEqual(ship_star_max(20121), 5)    # Javelin
        self.assertIsNone(ship_star_max(99999999))


if __name__ == '__main__':
    unittest.main()
