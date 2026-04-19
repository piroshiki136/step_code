import unittest

from blackjack.models import Card, Hand
from blackjack.rules import best_hand_value, compare_hands, dealer_should_hit, is_blackjack


def make_hand(cards: list[tuple[str, str]]) -> Hand:
    return Hand([Card(suit=suit, rank=rank) for rank, suit in cards])


class RulesTest(unittest.TestCase):
    def test_ace_adjustment_values(self) -> None:
        self.assertEqual(best_hand_value(make_hand([("A", "spades"), ("9", "clubs")])), 20)
        self.assertEqual(best_hand_value(make_hand([("A", "spades"), ("9", "clubs"), ("5", "hearts")])), 15)
        self.assertEqual(best_hand_value(make_hand([("A", "spades"), ("A", "clubs"), ("9", "hearts")])), 21)

    def test_blackjack_only_two_cards(self) -> None:
        self.assertTrue(is_blackjack(make_hand([("A", "spades"), ("K", "clubs")])))
        self.assertFalse(is_blackjack(make_hand([("A", "spades"), ("5", "clubs"), ("5", "hearts")])))

    def test_dealer_stands_on_soft_17_when_s17(self) -> None:
        soft_17 = make_hand([("A", "spades"), ("6", "clubs")])
        self.assertFalse(dealer_should_hit(soft_17, stand_on_soft_17=True))
        self.assertTrue(dealer_should_hit(soft_17, stand_on_soft_17=False))

    def test_compare_hands(self) -> None:
        self.assertEqual(
            compare_hands(
                make_hand([("K", "spades"), ("9", "clubs")]),
                make_hand([("8", "hearts"), ("9", "diamonds")]),
            ),
            "win",
        )
        self.assertEqual(
            compare_hands(
                make_hand([("10", "spades"), ("7", "clubs"), ("8", "hearts")]),
                make_hand([("9", "hearts"), ("8", "diamonds")]),
            ),
            "lose",
        )
        self.assertEqual(
            compare_hands(
                make_hand([("10", "spades"), ("9", "clubs")]),
                make_hand([("Q", "hearts"), ("9", "diamonds")]),
            ),
            "push",
        )


if __name__ == "__main__":
    unittest.main()
