import pygame  # pygameを使う

pygame.init()  # 初期化

W, H = 600, 400  # 画面サイズ
screen = pygame.display.set_mode((W, H))  # 画面
clock = pygame.time.Clock()  # FPS用
font_big = pygame.font.SysFont(None, 64)  # 大きい文字
font_small = pygame.font.SysFont(None, 36)  # 小さい文字

# TODO: 問題1 最初の画面をTITLEにする
scene = __(1)__  # "TITLE" / "GAME" / "RESULT" を画面の状態として使う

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

                # TODO: 問題2 ゲーム画面に切り替えて、ゲームをリセットする
                return __(2-1)__, __(2-2)__  # GAMEへ

            if current_scene == "RESULT":  # リザルトなら
                return "TITLE", start_time  # TITLEへ
    return current_scene, start_time  # 何もなければそのまま


def update_scene(current_scene, now, game_start):  # 更新処理
    if current_scene == "GAME":  # GAME中だけ
        remaining = limit_ms - (now - game_start)  # 残り時間

        # TODO: 問題3 時間切れでゲームをリザルト画面に切り替える
        if remaining __(3-1)__ 0:  # 0になったら
            return __(3-2)__  # RESULTへ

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

    # TODO: 問題4 入力処理を呼び出して、sceneとstart_timeを更新する
    scene, start_time = __(4)__(scene, now)  # event

    # TODO: 問題5 画面の更新処理を呼び出してsceneを更新する
    __(5-1)__ = __(5-2)__(scene, now, start_time)  # update

    # TODO: 問題6 画面の描画処理を呼び出す。適切な引数を渡す
    draw_scene(__(6-1)__, __(6-2)__, __(6-3)__)  # draw

    pygame.display.flip()  # 画面更新
    clock.tick(60)  # FPSを60にする
