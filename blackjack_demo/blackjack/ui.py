from __future__ import annotations

from dataclasses import dataclass
from enum import Enum, auto
from pathlib import Path

import pygame

from blackjack.assets import CardAssets
from blackjack.game import BlackjackGame, GameState


WINDOW_SIZE = (1280, 720)
FPS = 60
CARD_GAP = 22
DEALER_HAND_Y = 170
PLAYER_HAND_Y = 430


@dataclass
class Button:
    label: str
    key_hint: str
    rect: pygame.Rect
    action: str


class ScreenState(Enum):
    START = auto()
    PLAYING = auto()
    END = auto()


class BlackjackUI:
    def __init__(self) -> None:
        pygame.init()
        pygame.display.set_caption("ブラックジャック デモ")
        self.screen = pygame.display.set_mode(WINDOW_SIZE)
        self.clock = pygame.time.Clock()
        self.title_font = self._make_font(42, bold=True)
        self.text_font = self._make_font(28)
        self.small_font = self._make_font(22)
        self.assets = CardAssets(base_dir=Path(__file__).resolve().parent.parent / "assets")
        self.game = BlackjackGame(stand_on_soft_17=True)
        self.play_buttons = self._build_play_buttons()
        self.start_buttons = self._build_start_buttons()
        self.end_buttons = self._build_end_buttons()
        self.screen_state = ScreenState.START
        self.end_message = ""
        self.running = True

    def _make_font(self, size: int, bold: bool = False) -> pygame.font.Font:
        candidates = [
            "Noto Sans CJK JP",
            "Noto Sans JP",
            "Yu Gothic",
            "Meiryo",
            "Hiragino Sans",
            "MS Gothic",
            "IPAexGothic",
            "IPAGothic",
            "DejaVu Sans",
        ]
        for name in candidates:
            font_path = pygame.font.match_font(name)
            if font_path:
                font = pygame.font.Font(font_path, size)
                font.set_bold(bold)
                return font
        fallback = pygame.font.Font(None, size)
        fallback.set_bold(bold)
        return fallback

    def _build_play_buttons(self) -> list[Button]:
        base_x = WINDOW_SIZE[0] - 250
        base_y = WINDOW_SIZE[1] - 280
        width = 200
        height = 50
        gap = 16
        return [
            Button("ヒット", "H", pygame.Rect(base_x, base_y, width, height), "hit"),
            Button("スタンド", "S", pygame.Rect(base_x, base_y + (height + gap), width, height), "stand"),
            Button("次ラウンド", "N", pygame.Rect(base_x, base_y + 2 * (height + gap), width, height), "next"),
            Button("ゲーム終了", "E", pygame.Rect(base_x, base_y + 3 * (height + gap), width, height), "end_game"),
        ]

    def _build_start_buttons(self) -> list[Button]:
        width = 320
        height = 64
        x = (WINDOW_SIZE[0] - width) // 2
        y = WINDOW_SIZE[1] // 2 + 40
        return [Button("ゲーム開始", "ENTER", pygame.Rect(x, y, width, height), "start_game")]

    def _build_end_buttons(self) -> list[Button]:
        width = 320
        height = 64
        x = (WINDOW_SIZE[0] - width) // 2
        y = WINDOW_SIZE[1] // 2 + 40
        gap = 20
        return [
            Button("もう一度", "P", pygame.Rect(x, y, width, height), "play_again"),
            Button("スタート画面へ", "T", pygame.Rect(x, y + height + gap, width, height), "back_to_start"),
        ]

    def run(self) -> None:
        while self.running:
            self._handle_events()
            self._draw()
            pygame.display.flip()
            self.clock.tick(FPS)
        pygame.quit()

    def _handle_events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                self._handle_key(event.key)
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                self._handle_click(event.pos)

    def _handle_key(self, key: int) -> None:
        if key == pygame.K_ESCAPE:
            self.running = False
            return
        if self.screen_state == ScreenState.START:
            if key in {pygame.K_RETURN, pygame.K_KP_ENTER}:
                self._trigger_action("start_game")
            return
        if self.screen_state == ScreenState.PLAYING:
            if key == pygame.K_h:
                self._trigger_action("hit")
            elif key == pygame.K_s:
                self._trigger_action("stand")
            elif key == pygame.K_n:
                self._trigger_action("next")
            elif key == pygame.K_e:
                self._trigger_action("end_game")
            return
        if self.screen_state == ScreenState.END:
            if key == pygame.K_p:
                self._trigger_action("play_again")
            elif key == pygame.K_t:
                self._trigger_action("back_to_start")

    def _handle_click(self, pos: tuple[int, int]) -> None:
        for button in self._active_buttons():
            if button.rect.collidepoint(pos):
                self._trigger_action(button.action)
                return

    def _active_buttons(self) -> list[Button]:
        if self.screen_state == ScreenState.START:
            return self.start_buttons
        if self.screen_state == ScreenState.END:
            return self.end_buttons
        return self.play_buttons

    def _trigger_action(self, action: str) -> None:
        if action == "start_game":
            self.game.restart()
            self.screen_state = ScreenState.PLAYING
        elif action == "hit" and self.screen_state == ScreenState.PLAYING:
            self.game.player_hit()
        elif action == "stand" and self.screen_state == ScreenState.PLAYING:
            self.game.player_stand()
        elif action == "next" and self.screen_state == ScreenState.PLAYING and self.game.state == GameState.ROUND_END:
            self.game.start_round()
        elif action == "end_game" and self.screen_state == ScreenState.PLAYING:
            self.end_message = (
                f"最終スコア  勝:{self.game.wins}  敗:{self.game.losses}  分:{self.game.pushes}"
            )
            self.screen_state = ScreenState.END
        elif action == "play_again" and self.screen_state == ScreenState.END:
            self.game.restart()
            self.screen_state = ScreenState.PLAYING
        elif action == "back_to_start" and self.screen_state == ScreenState.END:
            self.screen_state = ScreenState.START

    def _draw(self) -> None:
        self._draw_background()
        if self.screen_state == ScreenState.START:
            self._draw_start_screen()
            return
        if self.screen_state == ScreenState.END:
            self._draw_end_screen()
            return
        self._draw_header()
        self._draw_hands()
        self._draw_status()
        self._draw_buttons()

    def _draw_background(self) -> None:
        self.screen.fill((9, 81, 48))
        pygame.draw.circle(self.screen, (18, 100, 61), (220, 130), 170)
        pygame.draw.circle(self.screen, (18, 100, 61), (1020, 580), 260)

    def _draw_header(self) -> None:
        title = self.title_font.render("ブラックジャック", True, (240, 239, 220))
        self.screen.blit(title, (40, 24))
        score = self.small_font.render(
            f"勝:{self.game.wins}  敗:{self.game.losses}  分:{self.game.pushes}",
            True,
            (238, 236, 225),
        )
        self.screen.blit(score, (40, 76))

    def _draw_start_screen(self) -> None:
        title = self.title_font.render("ブラックジャック", True, (240, 239, 220))
        subtitle = self.text_font.render("1人用デモ", True, (236, 236, 222))
        hint = self.small_font.render("ENTERで開始 / ESCで終了", True, (236, 236, 222))
        title_rect = title.get_rect(center=(WINDOW_SIZE[0] // 2, WINDOW_SIZE[1] // 2 - 110))
        subtitle_rect = subtitle.get_rect(center=(WINDOW_SIZE[0] // 2, WINDOW_SIZE[1] // 2 - 60))
        hint_rect = hint.get_rect(center=(WINDOW_SIZE[0] // 2, WINDOW_SIZE[1] // 2))
        self.screen.blit(title, title_rect)
        self.screen.blit(subtitle, subtitle_rect)
        self.screen.blit(hint, hint_rect)
        self._draw_buttons()

    def _draw_end_screen(self) -> None:
        title = self.title_font.render("ゲーム終了", True, (240, 239, 220))
        score = self.text_font.render(self.end_message, True, (236, 236, 222))
        hint = self.small_font.render("P: もう一度 / T: スタート画面へ / ESC: 終了", True, (236, 236, 222))
        title_rect = title.get_rect(center=(WINDOW_SIZE[0] // 2, WINDOW_SIZE[1] // 2 - 110))
        score_rect = score.get_rect(center=(WINDOW_SIZE[0] // 2, WINDOW_SIZE[1] // 2 - 60))
        hint_rect = hint.get_rect(center=(WINDOW_SIZE[0] // 2, WINDOW_SIZE[1] // 2))
        self.screen.blit(title, title_rect)
        self.screen.blit(score, score_rect)
        self.screen.blit(hint, hint_rect)
        self._draw_buttons()

    def _draw_hands(self) -> None:
        self._draw_hand(
            cards=self.game.dealer_hand.cards,
            x=60,
            y=DEALER_HAND_Y,
            hide_hole=self.game.hide_dealer_hole and self.game.state == GameState.PLAYER_TURN,
            label="ディーラー",
            value_text=(
                "?"
                if self.game.hide_dealer_hole and self.game.state == GameState.PLAYER_TURN
                else str(self.game.dealer_value())
            ),
        )
        self._draw_hand(
            cards=self.game.player_hand.cards,
            x=60,
            y=PLAYER_HAND_Y,
            hide_hole=False,
            label="プレイヤー",
            value_text=str(self.game.player_value()),
        )

    def _draw_hand(
        self,
        cards: list,
        x: int,
        y: int,
        hide_hole: bool,
        label: str,
        value_text: str,
    ) -> None:
        label_surface = self.text_font.render(f"{label}: {value_text}", True, (245, 245, 235))
        self.screen.blit(label_surface, (x, y - 42))

        for i, card in enumerate(cards):
            card_x = x + i * CARD_GAP + i * 90
            if hide_hole and i == 1:
                image = self.assets.get_back()
            else:
                image = self.assets.get_card(card)
            self.screen.blit(image, (card_x, y))

    def _draw_status(self) -> None:
        panel = pygame.Rect(420, 300, 520, 80)
        pygame.draw.rect(self.screen, (5, 52, 30), panel, border_radius=10)
        pygame.draw.rect(self.screen, (220, 220, 200), panel, border_radius=10, width=2)
        text = self.small_font.render(self.game.message, True, (236, 236, 222))
        self.screen.blit(text, (panel.x + 20, panel.y + 28))

    def _draw_buttons(self) -> None:
        for button in self._active_buttons():
            enabled = self._is_button_enabled(button.action)
            bg = (231, 186, 72) if enabled else (110, 110, 110)
            fg = (28, 28, 24) if enabled else (210, 210, 210)
            pygame.draw.rect(self.screen, bg, button.rect, border_radius=8)
            pygame.draw.rect(self.screen, (32, 32, 32), button.rect, border_radius=8, width=2)
            label = self.small_font.render(f"{button.label} [{button.key_hint}]", True, fg)
            label_rect = label.get_rect(center=button.rect.center)
            self.screen.blit(label, label_rect)

    def _is_button_enabled(self, action: str) -> bool:
        if self.screen_state != ScreenState.PLAYING:
            return True
        if action in {"hit", "stand"}:
            return self.game.state == GameState.PLAYER_TURN
        if action == "next":
            return self.game.state == GameState.ROUND_END
        if action == "end_game":
            return True
        return True


def run_game() -> None:
    BlackjackUI().run()
