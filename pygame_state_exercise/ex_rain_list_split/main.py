import pygame  # pygame

# TODO: 問題 importを適切にしよう
from config import __(1)__, __(2)__, __(3)__, __(4)__
from events import __(5)__
from rain_logic import __(6)__, __(7)__, __(8)__
from draw import __(9)__

pygame.init()  # 初期化

screen = pygame.display.set_mode((W, H))  # 画面
clock = pygame.time.Clock()  # FPS
font = pygame.font.SysFont(None, 28)  # 文字

drops = []  # 雨粒リスト
falling = True  # 落下中かどうか
next_spawn = pygame.time.get_ticks() + SPAWN_MS  # 次の生成時刻

while True:  # メインループ
    now = pygame.time.get_ticks()  # 現在時刻
    falling, reset_spawn = handle_events(falling)  # 入力

    if reset_spawn:  # 再開時
        next_spawn = now + SPAWN_MS  # 生成時刻を作り直す

    if falling:  # 動いているときだけ
        while now >= next_spawn:
            spawn_drop(drops, W)
            next_spawn = next_spawn + SPAWN_MS
        update_drops(drops)
        drops = filter_drops(drops, H)

    draw_screen(screen, font, W, H, drops, falling)
    pygame.display.flip()
    clock.tick(FPS)
