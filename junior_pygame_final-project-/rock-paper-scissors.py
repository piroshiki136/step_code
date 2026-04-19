import random

choices = ["ぐー", "ちょき", "ぱー"]

print("じゃんけんゲーム")
win_count = 0
lose_count = 0

# 削除予定: 勝率チェック用の自動シミュレーション
# while True:
#     run_test = input("勝率テストをしますか？(y/n): ").strip().lower()
#     if run_test in ("y", "n"):
#         break
#     print("y か n を入力してね。")
# if run_test == "y":
#     test_win = 0
#     test_lose = 0
#     test_draw = 0
#     test_rounds = 10000
#     for _ in range(test_rounds):
#         test_player = random.choice(choices)
#         test_computer = random.choice(choices)
#         if test_player == test_computer:
#             test_draw += 1
#         elif (
#             (test_player == "ぐー" and test_computer == "ちょき")
#             or (test_player == "ちょき" and test_computer == "ぱー")
#             or (test_player == "ぱー" and test_computer == "ぐー")
#         ):
#             test_win += 1
#         else:
#             test_lose += 1
#     print(
#         f"自動テスト {test_rounds}回: 勝ち {test_win} / 負け {test_lose} / あいこ {test_draw}"
#     )
#     print("-" * 20)
while True:
    while True:
        player = input("ぐー/ちょき/ぱー を入力してね: ").strip()
        if player in choices:
            break
        print("入力が正しくありません。もう一度入力してね。")

    while True:
        computer = random.choice(choices)
        print("あなた:", player)
        print("コンピュータ:", computer)

        if player == computer:
            print("あいこ！ もう一回！")
            while True:
                player = input("ぐー/ちょき/ぱー を入力してね: ").strip()
                if player in choices:
                    break
                print("入力が正しくありません。もう一度入力してね。")
            continue
        if (
            (player == "ぐー" and computer == "ちょき")
            or (player == "ちょき" and computer == "ぱー")
            or (player == "ぱー" and computer == "ぐー")
        ):
            print("あなたの勝ち！")
            win_count += 1
        else:
            print("あなたの負け...")
            lose_count += 1
        break

    print(f"いまの成績: {win_count}勝 {lose_count}敗")
    print("-" * 20)

    while True:
        again = input("もう一回やる？(y/n): ").strip().lower()
        if again in ("y", "n"):
            break
        print("y か n を入力してね。")
    if again == "n":
        print("おわり！")
        break
