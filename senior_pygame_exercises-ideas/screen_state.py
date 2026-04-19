import pygame  # pygameを使う

pygame.init()  # 初期化

W, H = 600, 400  # 画面サイズ
screen = pygame.display.set_mode((W, H))  # 画面
clock = pygame.time.Clock()  # FPS用
font_big = pygame.font.SysFont(None, 64)  # 大きい文字
font_small = pygame.font.SysFont(None, 36)  # 小さい文字

scene = "TITLE"  # "TITLE" / "GAME" / "RESULT"
start_time = 0  # ゲーム開始時刻
limit_ms = 5000  # 制限時間5秒


def reset_game(now):  # ここでリセット
    return now  # 開始時刻を返す


def handle_events(current_scene, now):  # 入力処理
    for event in pygame.event.get():  # イベントを全部見る
        if event.type == pygame.QUIT:  # 閉じるボタン
            pygame.quit()  # pygameを終了
            raise SystemExit  # プログラム終了
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:  # スペースキー
            if current_scene == "TITLE":  # タイトルなら
                return "GAME", reset_game(now)  # GAMEへ
            if current_scene == "RESULT":  # リザルトなら
                return "TITLE", start_time  # TITLEへ
    return current_scene, start_time  # 何もなければそのまま


def update_scene(current_scene, now, game_start):  # 更新処理
    if current_scene == "GAME":  # GAME中だけ
        remaining = limit_ms - (now - game_start)  # 残り時間
        if remaining <= 0:  # 0になったら
            return "RESULT"  # RESULTへ
    return current_scene  # それ以外は維持


def draw_scene(current_scene, now, game_start):  # 描画処理
    screen.fill((20, 20, 40))  # 背景色
    text = font_big.render(current_scene, True, (240, 240, 240))  # 画面名
    screen.blit(text, (W // 2 - text.get_width() // 2, H // 2 - 60))  # 中央
    if current_scene == "TITLE":  # タイトル画面
        hint = font_small.render("SPACE: start", True, (200, 200, 200))  # ヒント
        screen.blit(hint, (W // 2 - hint.get_width() // 2, H // 2 + 10))  # 表示
    if current_scene == "RESULT":  # リザルト画面
        hint = font_small.render("SPACE: title", True, (200, 200, 200))  # ヒント
        screen.blit(hint, (W // 2 - hint.get_width() // 2, H // 2 + 10))  # 表示
    if current_scene == "GAME":  # ゲーム画面
        remaining = limit_ms - (now - game_start)  # 残り時間
        if remaining < 0:  # 0未満防止
            remaining = 0  # 0にする
        sec = remaining / 1000.0  # 秒にする
        time_text = font_small.render(f"TIME: {sec:.1f}", True, (240, 240, 120))  # 時間文字
        screen.blit(time_text, (W // 2 - time_text.get_width() // 2, H // 2 + 10))  # 表示


while True:  # メインループ
    now = pygame.time.get_ticks()  # 今の時刻
    scene, start_time = handle_events(scene, now)  # event
    scene = update_scene(scene, now, start_time)  # update
    draw_scene(scene, now, start_time)  # draw
    pygame.display.flip()  # 画面更新
    clock.tick(60)  # FPSを60にする
