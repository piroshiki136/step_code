from __future__ import annotations

from dataclasses import dataclass
from enum import Enum, auto

from blackjack.models import Deck, Hand
from blackjack.rules import best_hand_value, compare_hands, dealer_should_hit, is_blackjack, is_bust


class GameState(Enum):
    PLAYER_TURN = auto()
    DEALER_TURN = auto()
    ROUND_END = auto()


@dataclass
class RoundResult:
    outcome: str
    message: str


class BlackjackGame:
    def __init__(self, stand_on_soft_17: bool = True) -> None:
        self.stand_on_soft_17 = stand_on_soft_17
        self.deck = Deck()
        self.player_hand = Hand()
        self.dealer_hand = Hand()
        self.state = GameState.ROUND_END
        self.message = ""
        self.hide_dealer_hole = True
        self.last_outcome = ""
        self.wins = 0
        self.losses = 0
        self.pushes = 0
        self.start_round()

    def start_round(self) -> None:
        if self.deck.remaining() < 15:
            self.deck.reset()
        self.player_hand.clear()
        self.dealer_hand.clear()
        self.hide_dealer_hole = True
        self.last_outcome = ""
        self.message = "あなたの手番です: ヒット(H) / スタンド(S)"
        self.state = GameState.PLAYER_TURN

        self.player_hand.add(self.deck.draw())
        self.dealer_hand.add(self.deck.draw())
        self.player_hand.add(self.deck.draw())
        self.dealer_hand.add(self.deck.draw())

        self._resolve_initial_blackjack()

    def restart(self) -> None:
        self.deck.reset()
        self.wins = 0
        self.losses = 0
        self.pushes = 0
        self.start_round()

    def player_hit(self) -> None:
        if self.state != GameState.PLAYER_TURN:
            return
        self.player_hand.add(self.deck.draw())
        if is_bust(self.player_hand):
            self.hide_dealer_hole = False
            self._finish_round("lose")

    def player_stand(self) -> None:
        if self.state != GameState.PLAYER_TURN:
            return
        self.state = GameState.DEALER_TURN
        self.hide_dealer_hole = False
        self.run_dealer_turn()

    def run_dealer_turn(self) -> None:
        if self.state != GameState.DEALER_TURN:
            return
        while dealer_should_hit(self.dealer_hand, stand_on_soft_17=self.stand_on_soft_17):
            self.dealer_hand.add(self.deck.draw())
        outcome = compare_hands(self.player_hand, self.dealer_hand)
        self._finish_round(outcome)

    def _resolve_initial_blackjack(self) -> None:
        player_bj = is_blackjack(self.player_hand)
        dealer_bj = is_blackjack(self.dealer_hand)
        if player_bj or dealer_bj:
            self.hide_dealer_hole = False
            outcome = compare_hands(self.player_hand, self.dealer_hand)
            self._finish_round(outcome)

    def _finish_round(self, outcome: str) -> None:
        self.state = GameState.ROUND_END
        self.last_outcome = outcome
        if outcome == "win":
            self.wins += 1
            self.message = "あなたの勝ちです! Nで次のラウンドへ。"
        elif outcome == "lose":
            self.losses += 1
            if is_bust(self.player_hand):
                self.message = "バースト。あなたの負けです。Nで次のラウンドへ。"
            else:
                self.message = "あなたの負けです。Nで次のラウンドへ。"
        else:
            self.pushes += 1
            self.message = "引き分けです。Nで次のラウンドへ。"

    def player_value(self) -> int:
        return best_hand_value(self.player_hand)

    def dealer_value(self) -> int:
        return best_hand_value(self.dealer_hand)
