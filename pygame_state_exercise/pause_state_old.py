import random  # 乱数
import pygame  # pygame

pygame.init()  # 初期化

W, H = 600, 400  # 画面サイズ
screen = pygame.display.set_mode((W, H))  # 画面
clock = pygame.time.Clock()  # FPS
font = pygame.font.SysFont(None, 40)  # 文字
big_font = pygame.font.SysFont(None, 80)  # 大きい文字

scene = "PLAY"  # "PLAY" / "PAUSE"
drops = []  # 雨粒リスト
next_spawn = pygame.time.get_ticks() + 200  # 次の生成時刻


def handle_events(current_scene):  # 入力処理
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if current_scene == "PLAY":
                return "PAUSE"
            return "PLAY"
    return current_scene


def spawn_drop(drops_list):  # 1個生成
    x = random.randint(0, W)
    y = -10
    speed = random.randint(3, 6)
    drops_list.append([x, y, speed])


def update_drops(drops_list):  # 落下更新
    for d in drops_list:
        d[1] += d[2]


def filter_drops(drops_list):  # 画面外を削除
    kept = []
    for d in drops_list:
        if d[1] <= H + 10:
            kept.append(d)
    return kept


def update_rain(drops_list, now, next_time):  # PLAY中だけ呼ぶ
    if now >= next_time:
        spawn_drop(drops_list)
        next_time = next_time + 200
    update_drops(drops_list)
    drops_list = filter_drops(drops_list)
    return drops_list, next_time


def draw_rain(drops_list):  # 雨粒描画
    for x, y, _speed in drops_list:
        pygame.draw.circle(screen, (255, 255, 255), (x, int(y)), 3)


def draw_pause_overlay():  # PAUSEの重ね描画
    overlay = pygame.Surface((W, H))
    overlay.set_alpha(160)
    overlay.fill((0, 0, 0))
    screen.blit(overlay, (0, 0))
    text = big_font.render("PAUSED", True, (255, 255, 255))
    screen.blit(text, (W // 2 - text.get_width() // 2, H // 2 - 40))


def draw_scene(current_scene, drops_list):  # 描画
    screen.fill((20, 20, 40))
    draw_rain(drops_list)
    label = font.render(current_scene, True, (200, 200, 200))
    screen.blit(label, (10, 10))
    hint = font.render("SPACE: toggle", True, (200, 200, 200))
    screen.blit(hint, (10, 50))
    count = font.render(f"Rain: {len(drops_list)}", True, (200, 200, 200))
    screen.blit(count, (10, 90))
    if current_scene == "PAUSE":
        draw_pause_overlay()


while True:
    now = pygame.time.get_ticks()
    scene = handle_events(scene)

    if scene == "PLAY":
        # ここで止めている（PAUSE中は呼ばれない）
        drops, next_spawn = update_rain(drops, now, next_spawn)

    draw_scene(scene, drops)
    pygame.display.flip()
    clock.tick(60)
