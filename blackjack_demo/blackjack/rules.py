from __future__ import annotations

from blackjack.models import Card, Hand


def card_value(card: Card) -> int:
    if card.rank in {"J", "Q", "K"}:
        return 10
    if card.rank == "A":
        return 11
    return int(card.rank)


def hand_value_options(hand: Hand) -> set[int]:
    totals = {0}
    for card in hand.cards:
        if card.rank == "A":
            new_totals = set()
            for total in totals:
                new_totals.add(total + 1)
                new_totals.add(total + 11)
            totals = new_totals
        else:
            value = card_value(card)
            totals = {total + value for total in totals}
    return totals


def best_hand_value(hand: Hand) -> int:
    options = hand_value_options(hand)
    valid = [value for value in options if value <= 21]
    return max(valid) if valid else min(options)


def is_soft_hand(hand: Hand) -> bool:
    options = hand_value_options(hand)
    best = best_hand_value(hand)
    return best <= 21 and (best - 10) in options


def is_blackjack(hand: Hand) -> bool:
    return len(hand.cards) == 2 and best_hand_value(hand) == 21


def is_bust(hand: Hand) -> bool:
    return best_hand_value(hand) > 21


def dealer_should_hit(hand: Hand, stand_on_soft_17: bool = True) -> bool:
    value = best_hand_value(hand)
    if value < 17:
        return True
    if value > 17:
        return False
    if stand_on_soft_17:
        return False
    return is_soft_hand(hand)


def compare_hands(player: Hand, dealer: Hand) -> str:
    player_bj = is_blackjack(player)
    dealer_bj = is_blackjack(dealer)

    if player_bj and dealer_bj:
        return "push"
    if player_bj:
        return "win"
    if dealer_bj:
        return "lose"

    if is_bust(player):
        return "lose"
    if is_bust(dealer):
        return "win"

    player_score = best_hand_value(player)
    dealer_score = best_hand_value(dealer)

    if player_score > dealer_score:
        return "win"
    if player_score < dealer_score:
        return "lose"
    return "push"
