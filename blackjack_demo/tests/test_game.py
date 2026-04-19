import unittest

from blackjack.game import BlackjackGame, GameState
from blackjack.models import Card


class FixedDeck:
    def __init__(self, cards: list[Card]) -> None:
        self.cards = cards[:]

    def draw(self) -> Card:
        return self.cards.pop(0)

    def remaining(self) -> int:
        return len(self.cards)

    def reset(self) -> None:
        return


class GameFlowTest(unittest.TestCase):
    def test_round_state_flow_player_stand_to_end(self) -> None:
        game = BlackjackGame()
        game.deck = FixedDeck(
            [
                Card("spades", "10"),  # P1
                Card("hearts", "9"),  # D1
                Card("clubs", "7"),  # P2
                Card("diamonds", "6"),  # D2 -> 15
                Card("clubs", "2"),  # dealer hits to 17
            ]
        )
        game.start_round()
        self.assertEqual(game.state, GameState.PLAYER_TURN)
        game.player_stand()
        self.assertEqual(game.state, GameState.ROUND_END)
        self.assertEqual(game.last_outcome, "push")

    def test_player_bust_ends_round(self) -> None:
        game = BlackjackGame()
        game.deck = FixedDeck(
            [
                Card("spades", "10"),  # P1
                Card("hearts", "5"),  # D1
                Card("clubs", "8"),  # P2
                Card("diamonds", "9"),  # D2
                Card("clubs", "7"),  # player hit -> bust
            ]
        )
        game.start_round()
        game.player_hit()
        self.assertEqual(game.state, GameState.ROUND_END)
        self.assertEqual(game.last_outcome, "lose")

    def test_initial_blackjack_is_resolved_immediately(self) -> None:
        game = BlackjackGame()
        game.deck = FixedDeck(
            [
                Card("spades", "A"),  # P1
                Card("hearts", "9"),  # D1
                Card("clubs", "K"),  # P2 -> blackjack
                Card("diamonds", "7"),  # D2
            ]
        )
        game.start_round()
        self.assertEqual(game.state, GameState.ROUND_END)
        self.assertEqual(game.last_outcome, "win")

if __name__ == "__main__":
    unittest.main()
