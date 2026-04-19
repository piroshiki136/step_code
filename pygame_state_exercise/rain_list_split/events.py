import pygame  # pygame


def handle_events(is_falling):  # 入力処理
    reset_spawn = False
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            is_falling = not is_falling
            if is_falling:
                reset_spawn = True
    return is_falling, reset_spawn
