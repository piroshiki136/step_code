import random  # 乱数
import pygame  # pygame

pygame.init()  # 初期化

W, H = 600, 400  # 画面サイズ
screen = pygame.display.set_mode((W, H))  # 画面
clock = pygame.time.Clock()  # FPS
font = pygame.font.SysFont(None, 40)  # 文字
big_font = pygame.font.SysFont(None, 80)  # 大きい文字

# TODO: 問題1 初期状態をPLAYにする
scene = __(1)__  # "PLAY" / "PAUSE"

drops = []  # 雨粒リスト
next_spawn = pygame.time.get_ticks() + 200  # 次の生成時刻
remain_to_spawn = 200  # 次の生成までの残り時間


def handle_events(current_scene, now, next_time, remain):  # 入力処理
    for event in pygame.event.get():  # イベントを全部見る
        if event.type == pygame.QUIT:  # 閉じるボタン
            pygame.quit()  # pygameを終了
            raise SystemExit  # プログラム終了

        # TODO: 問題2 スペースキーでPAUSE/PLAY切り替え
        if event.type == pygame.KEYDOWN and event.key == pygame.__(2-1)__:  # スペースキー
            if current_scene == __(2-2)__:  # PLAY中なら

                # TODO: 問題3 次の生成までの残り時間を保存するための処理
                remain = __(3-1) - __(3-2)__  # 次の生成までの残り ※(次の生成時刻) - (今の時刻)
                if remain < 0:  # マイナス防止
                    remain = __(3-3)__  # 0にする

                return "PAUSE", next_time, remain  # PAUSEへ

            # TODO: 問題4 次の生成時刻を再計算するための処理
            next_time = __(4-1)__ + __(4-2)__  # 再開時の次の生成時刻 ※(今の時刻) + (残り時間)

            return "PLAY", next_time, remain  # PLAYへ

    return current_scene, next_time, remain  # 変化なし


def spawn_drop(drops_list):  # 1個生成
    x = random.randint(0, W)  # x位置
    y = -10  # 上から少し上
    speed = random.randint(3, 6)  # 落下速度
    drops_list.append([x, y, speed])  # 追加


def update_drops(drops_list):  # 落下更新
    for d in drops_list:  # 全部の雨粒
        d[1] += d[2]  # yに速度を足す


def filter_drops(drops_list):  # 画面外を削除
    kept = []  # 残すリスト
    for d in drops_list:  # 全部の雨粒
        if d[1] <= H + 10:  # まだ画面内
            kept.append(d)  # 残す
    return kept  # 残したリスト


def update_rain(drops_list, now, next_time):  # PLAY中だけ呼ぶ
    if now >= next_time:  # 生成タイミング
        spawn_drop(drops_list)  # 雨粒を作る
        next_time = next_time + 200  # 次の生成時刻
    update_drops(drops_list)  # 落下を進める
    drops_list = filter_drops(drops_list)  # 画面外を消す
    return drops_list, next_time  # 更新結果


def draw_rain(drops_list):  # 雨粒描画
    for x, y, _speed in drops_list:  # 雨粒ごと
        pygame.draw.circle(screen, (255, 255, 255), (x, int(y)), 3)  # 白い円


def draw_pause_overlay():  # PAUSEの重ね描画

    # TODO: 問題5 半透明な黒い板を画面に重ねる
    overlay = pygame.__(5-1)__((W, H))  # 透明板
    overlay.__(5-2)__(160)  # 透明度
    overlay.fill((0, 0, 0))  # 黒
    screen.blit(__(5-3)__, (0, 0))  # 画面に重ねる

    text = big_font.render("PAUSED", True, (255, 255, 255))  # 文字
    screen.blit(text, (W // 2 - text.get_width() // 2, H // 2 - 40))  # 中央


def draw_scene(current_scene, drops_list):  # 描画
    screen.fill((20, 20, 40))  # 背景
    draw_rain(drops_list)  # 雨粒
    label = font.render(current_scene, True, (200, 200, 200))  # 状態文字
    screen.blit(label, (10, 10))  # 左上
    hint = font.render("SPACE: toggle", True, (200, 200, 200))  # 操作ヒント
    screen.blit(hint, (10, 50))  # 左上
    count = font.render(f"Rain: {len(drops_list)}", True, (200, 200, 200))  # 数
    screen.blit(count, (10, 90))  # 左上
    if current_scene == "PAUSE":  # PAUSEなら
        draw_pause_overlay()  # 重ね描画


while True:  # メインループ
    now = pygame.time.get_ticks()  # 今の時刻
    scene, next_spawn, remain_to_spawn = handle_events(scene, now, next_spawn, remain_to_spawn)  # 入力処理

    # TODO: 問題6 PLAY中だけ雨の更新を行う処理
    if scene == __(6-1)__:  # PLAY中だけ
        drops, next_spawn = __(6-2)__(drops, now, __(6-3)__)  # ここで止めている

    draw_scene(scene, drops)  # 描画
    pygame.display.flip()  # 画面更新
    clock.tick(60)  # FPSを60にする
