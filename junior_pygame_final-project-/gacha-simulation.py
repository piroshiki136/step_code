import random

print("ガチャシミュレーション")

star3_items = ["スライムのしっぽ", "木のつえ", "布のふく", "小さなメダル"]
star4_items = ["銀の剣", "魔法のローブ", "力の指輪"]
star5_items = ["伝説の剣", "天空のよろい"]

print("出現率: 星3 80% / 星4 18% / 星5 2%")
print("天井: 30回で星5確定 (星5が出たらリセット)")

pity_count = 0
count_3 = 0
count_4 = 0
count_5 = 0

while True:
    while True:
        pulls_input = input("何回まわす？(数字): ").strip()
        if pulls_input.isdigit() and int(pulls_input) > 0:
            pulls = int(pulls_input)
            break
        print("正しい数字を入力してね。")

    print("-" * 20)

    for i in range(1, pulls + 1):
        pity_count += 1
        forced_pity = pity_count >= 30

        if forced_pity:
            rarity = 5
        else:
            roll = random.randint(1, 100)
            if roll <= 2:
                rarity = 5
            elif roll <= 20:
                rarity = 4
            else:
                rarity = 3

        if rarity == 5:
            item = random.choice(star5_items)
            count_5 += 1
            pity_count = 0
            if forced_pity:
                print(f"{i}回目: 星5 !!!{item}!!! (天井確定)")
            else:
                print(f"{i}回目: 星5 !!!{item}!!!")
        elif rarity == 4:
            item = random.choice(star4_items)
            count_4 += 1
            print(f"{i}回目: 星4 !!{item}!!")
        else:
            item = random.choice(star3_items)
            count_3 += 1
            print(f"{i}回目: 星3 {item}")

    print("-" * 20)
    print(f"結果: 星5 {count_5}個 / 星4 {count_4}個 / 星3 {count_3}個")

    while True:
        again = input("続けてまわす？(y/n): ").strip().lower()
        if again in ("y", "n"):
            break
        print("y か n を入力してね。")
    if again == "n":
        print("おわり！")
        break
