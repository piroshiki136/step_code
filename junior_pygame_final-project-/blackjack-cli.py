import random

print("ブラックジャック")

while True:
    money_input = input("最初の所持金を入力してね(数字): ").strip()
    if money_input.isdigit() and int(money_input) > 0:
        money = int(money_input)
        initial_money = money
        break
    print("正しい数字を入力してね。")

while money > 0:
    print("-" * 20)
    print(f"所持金: {money}")

    while True:
        bet_input = input("掛け金を入力してね(数字): ").strip()
        if bet_input.isdigit():
            bet = int(bet_input)
            if 1 <= bet <= money:
                break
        print("1以上で所持金以下の数字を入力してね。")

    deck = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"] * 4
    random.shuffle(deck)

    player_hand = [deck.pop(), deck.pop()]
    dealer_hand = [deck.pop(), deck.pop()]

    player_total = 0
    player_aces = 0
    for card in player_hand:
        if card == "A":
            player_total += 11
            player_aces += 1
        elif card in ("J", "Q", "K"):
            player_total += 10
        else:
            player_total += int(card)
    while player_total > 21 and player_aces > 0:
        player_total -= 10
        player_aces -= 1

    dealer_total = 0
    dealer_aces = 0
    for card in dealer_hand:
        if card == "A":
            dealer_total += 11
            dealer_aces += 1
        elif card in ("J", "Q", "K"):
            dealer_total += 10
        else:
            dealer_total += int(card)
    while dealer_total > 21 and dealer_aces > 0:
        dealer_total -= 10
        dealer_aces -= 1

    print(f"あなたの手札: {' '.join(player_hand)} (合計 {player_total})")
    print(f"ディーラーの手札: {dealer_hand[0]} ?")

    player_bust = False
    while player_total < 21:
        action = input("引く？(h:引く / s:止める): ").strip().lower()
        if action == "h":
            card = deck.pop()
            player_hand.append(card)
            if card == "A":
                player_total += 11
                player_aces += 1
            elif card in ("J", "Q", "K"):
                player_total += 10
            else:
                player_total += int(card)
            while player_total > 21 and player_aces > 0:
                player_total -= 10
                player_aces -= 1
            print(f"あなたの手札: {' '.join(player_hand)} (合計 {player_total})")
        elif action == "s":
            break
        else:
            print("h か s を入力してね。")

    if player_total > 21:
        player_bust = True

    if player_bust:
        print("バースト！あなたの負け...")
        money -= bet
        diff = money - initial_money
        print(f"所持金: {money} ({diff})")
    else:
        while dealer_total < 17:
            card = deck.pop()
            dealer_hand.append(card)
            if card == "A":
                dealer_total += 11
                dealer_aces += 1
            elif card in ("J", "Q", "K"):
                dealer_total += 10
            else:
                dealer_total += int(card)
            while dealer_total > 21 and dealer_aces > 0:
                dealer_total -= 10
                dealer_aces -= 1

        print(f"ディーラーの手札: {' '.join(dealer_hand)} (合計 {dealer_total})")
        print(f"あなたの手札: {' '.join(player_hand)} (合計 {player_total})")

        if dealer_total > 21:
            print("ディーラーがバースト！あなたの勝ち！")
            money += bet
        elif dealer_total > player_total:
            print("あなたの負け...")
            money -= bet
        elif dealer_total < player_total:
            print("あなたの勝ち！")
            money += bet
        else:
            print("引き分け")
        diff = money - initial_money
        print(f"所持金: {money} ({diff})")

    print("-" * 20)

    if money <= 0:
        diff = money - initial_money
        print("所持金がなくなったよ。おわり！")
        print(f"最終所持金: {money} ({diff})")
        break

    while True:
        again = input("続けて遊ぶ？(y/n): ").strip().lower()
        if again in ("y", "n"):
            break
        print("y か n を入力してね。")
    if again == "n":
        diff = money - initial_money
        print("おわり！")
        print(f"最終所持金: {money} ({diff})")
        break
