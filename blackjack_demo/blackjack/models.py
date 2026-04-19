from __future__ import annotations

from dataclasses import dataclass, field
import random


SUITS = ("spades", "hearts", "diamonds", "clubs")
RANKS = ("A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K")


@dataclass(frozen=True)
class Card:
    suit: str
    rank: str

    @property
    def image_key(self) -> str:
        return f"{self.rank}_{self.suit}"

    @property
    def is_red(self) -> bool:
        return self.suit in {"hearts", "diamonds"}


@dataclass
class Hand:
    cards: list[Card] = field(default_factory=list)

    def add(self, card: Card) -> None:
        self.cards.append(card)

    def clear(self) -> None:
        self.cards.clear()


class Deck:
    def __init__(self) -> None:
        self._cards: list[Card] = []
        self.reset()

    def reset(self) -> None:
        self._cards = [Card(suit=suit, rank=rank) for suit in SUITS for rank in RANKS]
        self.shuffle()

    def shuffle(self) -> None:
        random.shuffle(self._cards)

    def draw(self) -> Card:
        if not self._cards:
            self.reset()
        return self._cards.pop()

    def remaining(self) -> int:
        return len(self._cards)
