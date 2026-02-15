choco = 120
num = 5        # 買う数(ここを自由に変えてみて！)
money = 1000    # 持ってるお金

total = choco * num

if total > money:
    # もし、合計が持ってるお金より大きかったら
    print("お金が足りないよ！買えません。")
else:
    # そうじゃなければ（お金が足りていれば）
    change = money - total
    print(f"お釣りは{change}円です。まいどあり！")