import pygame  # pygame


def draw_screen(screen, font, width, height, drops_list, is_falling):  # 描画
    screen.fill((0, 0, 0))
    for x, y, _speed in drops_list:
        pygame.draw.circle(screen, (255, 255, 255), (x, int(y)), 3)
    if is_falling:
        state_text = "RUNNING"
        state_color = (80, 220, 120)
    else:
        state_text = "STOPPED"
        state_color = (240, 90, 90)
    info = font.render(f"{state_text}  Rain: {len(drops_list)}", True, state_color)
    screen.blit(info, (width - info.get_width() - 10, 10))
    hint = font.render("SPACE: start/stop", True, (200, 200, 200))
    screen.blit(hint, (10, 10))
