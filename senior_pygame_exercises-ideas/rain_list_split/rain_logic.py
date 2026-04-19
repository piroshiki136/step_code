import random  # 乱数


def spawn_drop(drops_list, width):  # 1個生成
    x = random.randrange(width)
    y = -10
    speed = random.randrange(3, 7)
    drops_list.append([x, y, speed])


def update_drops(drops_list):  # 落下更新
    for d in drops_list:
        d[1] += d[2]


def filter_drops(drops_list, height):  # 画面外を削除
    kept = []
    for d in drops_list:
        if d[1] <= height + 10:
            kept.append(d)
    return kept
