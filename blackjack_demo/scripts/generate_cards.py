from __future__ import annotations

import os
from pathlib import Path

import pygame


OUT_DIR = Path(__file__).resolve().parent.parent / "assets" / "cards"
SUITS = {
    "S": ("spades", (20, 20, 20)),
    "H": ("hearts", (190, 40, 40)),
    "D": ("diamonds", (190, 40, 40)),
    "C": ("clubs", (20, 20, 20)),
}
RANKS = ("A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K")
CARD_SIZE = (220, 308)


def draw_front(rank: str, suit_code: str, color: tuple[int, int, int]) -> pygame.Surface:
    surface = pygame.Surface(CARD_SIZE, pygame.SRCALPHA)
    surface.fill((255, 255, 255))
    pygame.draw.rect(surface, (25, 25, 25), surface.get_rect(), border_radius=14, width=4)
    font = pygame.font.SysFont("dejavusans", 52, bold=True)
    small = pygame.font.SysFont("dejavusans", 36, bold=True)
    corner_rank = font.render(rank, True, color)
    corner_suit = small.render(suit_code, True, color)
    surface.blit(corner_rank, (16, 10))
    surface.blit(corner_suit, (21, 68))
    center = font.render(f"{rank}{suit_code}", True, color)
    center_rect = center.get_rect(center=(CARD_SIZE[0] // 2, CARD_SIZE[1] // 2))
    surface.blit(center, center_rect)
    return surface


def draw_back() -> pygame.Surface:
    surface = pygame.Surface(CARD_SIZE, pygame.SRCALPHA)
    surface.fill((28, 70, 130))
    pygame.draw.rect(surface, (248, 248, 248), surface.get_rect(), border_radius=14, width=4)
    for x in range(12, CARD_SIZE[0] - 10, 15):
        pygame.draw.line(surface, (62, 108, 180), (x, 8), (x, CARD_SIZE[1] - 8), 3)
    return surface


def main() -> None:
    os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
    pygame.init()
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    back = draw_back()
    pygame.image.save(back, str(OUT_DIR / "back.png"))

    for suit_code, (_, color) in SUITS.items():
        for rank in RANKS:
            front = draw_front(rank, suit_code, color)
            pygame.image.save(front, str(OUT_DIR / f"{rank}_{suit_code}.png"))

    pygame.quit()
    print(f"generated {len(RANKS) * len(SUITS) + 1} images under {OUT_DIR}")


if __name__ == "__main__":
    main()
