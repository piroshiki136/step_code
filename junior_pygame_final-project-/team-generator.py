import random

print("チーム分けシステム")

while True:
    while True:
        members_input = input("メンバーを空白区切りで入力してね: ").strip()
        if members_input:
            members = members_input.split()
            if len(members) >= 2:
                break
        print("2人以上の名前を空白区切りで入力してね。")

    print("入力されたメンバー:", " ".join(members))
    while True:
        ok = input("これでいい？(y/n): ").strip().lower()
        if ok in ("y", "n"):
            break
        print("y か n を入力してね。")
    if ok == "n":
        continue

    while True:
        team_count_input = input("チーム数を入力してね(数字): ").strip()
        if team_count_input.isdigit():
            team_count = int(team_count_input)
            if 2 <= team_count <= len(members):
                break
        print("2以上でメンバー数以下の数字を入力してね。")

    print(f"チーム数: {team_count}")
    while True:
        ok = input("これでいい？(y/n): ").strip().lower()
        if ok in ("y", "n"):
            break
        print("y か n を入力してね。")
    if ok == "n":
        continue

    while True:
        shuffled = members[:]
        random.shuffle(shuffled)

        teams = []
        for _ in range(team_count):
            teams.append([])

        for i, member in enumerate(shuffled):
            teams[i % team_count].append(member)

        print("-" * 20)
        print("チーム分け結果:")
        for i, team in enumerate(teams, start=1):
            print(f"チーム{i}: {' '.join(team)}")
        print("-" * 20)

        while True:
            again = input("同じ条件でもう一度やる？(y/n): ").strip().lower()
            if again in ("y", "n"):
                break
            print("y か n を入力してね。")
        if again == "y":
            continue
        print("おわり！")
        break
    break
