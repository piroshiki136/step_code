from __future__ import annotations

from pathlib import Path

import pygame

from blackjack.models import Card


SUIT_CODE = {
    "spades": "S",
    "hearts": "H",
    "diamonds": "D",
    "clubs": "C",
}


class CardAssets:
    def __init__(self, base_dir: Path, card_size: tuple[int, int] = (110, 154)) -> None:
        self.base_dir = base_dir
        self.card_size = card_size
        self.cache: dict[str, pygame.Surface] = {}
        self.back_cache: pygame.Surface | None = None
        self.font = pygame.font.SysFont("dejavusans", 26, bold=True)
        self.small_font = pygame.font.SysFont("dejavusans", 18, bold=True)

    def get_card(self, card: Card) -> pygame.Surface:
        if card.image_key in self.cache:
            return self.cache[card.image_key]

        suit = SUIT_CODE[card.suit]
        filename = f"{card.rank}_{suit}.png"
        path = self.base_dir / "cards" / filename

        if path.exists():
            image = pygame.image.load(str(path)).convert_alpha()
            surface = pygame.transform.smoothscale(image, self.card_size)
        else:
            surface = self._fallback_front(card.rank, suit, card.is_red)
        self.cache[card.image_key] = surface
        return surface

    def get_back(self) -> pygame.Surface:
        if self.back_cache is not None:
            return self.back_cache

        path = self.base_dir / "cards" / "back.png"
        if path.exists():
            image = pygame.image.load(str(path)).convert_alpha()
            surface = pygame.transform.smoothscale(image, self.card_size)
        else:
            surface = self._fallback_back()
        self.back_cache = surface
        return surface

    def _fallback_front(self, rank: str, suit_code: str, is_red: bool) -> pygame.Surface:
        width, height = self.card_size
        surface = pygame.Surface((width, height), pygame.SRCALPHA)
        surface.fill((255, 255, 255))
        pygame.draw.rect(surface, (24, 24, 24), surface.get_rect(), border_radius=8, width=3)
        color = (190, 40, 40) if is_red else (20, 20, 20)
        top = self.font.render(rank, True, color)
        suit = self.small_font.render(suit_code, True, color)
        surface.blit(top, (10, 8))
        surface.blit(suit, (12, 38))
        center = self.font.render(f"{rank}{suit_code}", True, color)
        center_rect = center.get_rect(center=(width // 2, height // 2))
        surface.blit(center, center_rect)
        return surface

    def _fallback_back(self) -> pygame.Surface:
        width, height = self.card_size
        surface = pygame.Surface((width, height), pygame.SRCALPHA)
        surface.fill((26, 66, 125))
        pygame.draw.rect(surface, (240, 240, 240), surface.get_rect(), border_radius=8, width=3)
        for x in range(10, width - 10, 14):
            pygame.draw.line(surface, (60, 105, 175), (x, 8), (x, height - 8), 2)
        return surface
