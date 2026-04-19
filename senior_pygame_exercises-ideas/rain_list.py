import random  # 乱数を使うため
import pygame  # pygameを使うため

pygame.init()  # pygameの初期化

W, H = 600, 400  # 画面サイズ
screen = pygame.display.set_mode((W, H))  # 画面を作る
clock = pygame.time.Clock()  # FPS管理用の時計
font = pygame.font.SysFont(None, 28)  # 文字表示用フォント

drops = []  # 雨粒のリスト
falling = True  # 落下中かどうか
next_spawn = pygame.time.get_ticks() + 200  # 次に出す時刻


def handle_events(is_falling):  # 入力処理
    reset_spawn = False  # 再開時に生成時刻を作り直すか

    for event in pygame.event.get():  # イベントを全部見る
        if event.type == pygame.QUIT:  # 閉じるボタン
            pygame.quit()  # pygameを終了
            raise SystemExit  # プログラム終了
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:  # スペースキー
            is_falling = not is_falling  # 開始/停止を切り替え
            if is_falling:  # 再開したとき
                reset_spawn = True  # 生成時刻を作り直す

    return is_falling, reset_spawn  # 状態を返す


def spawn_drop(drops_list):  # 雨粒を1つ作る
    x = random.randrange(W)  # x位置
    y = -10  # 画面の上から少し上
    speed = random.randrange(3, 7)  # 落下速度
    drops_list.append([x, y, speed])  # リストに追加


def update_drops(drops_list):  # 雨粒を落下させる
    for d in drops_list:  # 全部の雨粒
        d[1] += d[2]  # yに速度を足す


def filter_drops(drops_list):  # 画面外の雨粒を消す
    kept = []  # 残すリスト

    for d in drops_list:  # 全部の雨粒
        if d[1] <= H + 10:  # まだ画面内
            kept.append(d)  # 残す

    return kept  # 残したリスト


def print_drops(drops_list, label):  # 中身を表示する
    max_show = 5  # 表示する最大数

    if len(drops_list) <= max_show:  # 少ないとき
        print(label, "drops=", drops_list)  # 全部表示

    else:  # 多いとき
        head = drops_list[:max_show]  # 先頭だけ
        print(label, f"drops({len(drops_list)})=", head, "...")  # 省略表示


def draw_screen(drops_list, is_falling):  # 画面描画
    screen.fill((0, 0, 0))  # 背景を黒で塗る

    for x, y, _speed in drops_list:  # 雨粒を描く
        pygame.draw.circle(screen, (255, 255, 255), (x, int(y)), 3)  # 白い円

    if is_falling:  # 動いているとき
        state_text = "RUNNING"  # 表示文字
        state_color = (80, 220, 120)  # 緑色

    else:  # 止まっているとき
        state_text = "STOPPED"  # 表示文字
        state_color = (240, 90, 90)  # 赤色

    info = font.render(f"{state_text}  Rain: {len(drops_list)}", True, state_color)  # 文字画像
    screen.blit(info, (W - info.get_width() - 10, 10))  # 右上に表示
    hint = font.render("SPACE: start/stop", True, (200, 200, 200))  # ヒント文字
    screen.blit(hint, (10, 10))  # 左上に表示


while True:  # メインループ
    now = pygame.time.get_ticks()  # 今の時刻
    falling, reset_spawn = handle_events(falling)  # 入力処理

    if reset_spawn:  # 再開したとき
        next_spawn = now + 200  # 次の生成時刻を作り直す

    if falling: # 動いているとき
        while now >= next_spawn:  # 生成時刻を過ぎていたら
            spawn_drop(drops)  # 雨粒を作る
            print_drops(drops, "生成:")  # 中身を表示
            next_spawn = next_spawn + 200  # 次の生成時刻へ

    if falling:  # 動いているときだけ
        update_drops(drops)  # 落下を更新
        filtered = filter_drops(drops)  # 画面外を消す
        if len(filtered) != len(drops):  # 消えたときだけ
            drops = filtered  # 更新
            print_drops(drops, "削除:")  # 中身を表示
        else:  # 消えないとき
            drops = filtered  # 更新

    draw_screen(drops, falling)  # 描画
    pygame.display.flip()  # 画面を更新
    clock.tick(60)  # FPSを60にする
