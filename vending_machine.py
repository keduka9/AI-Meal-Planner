# お財布の中身
wallet = 5000

# チョコの値段と、買う数
price = 120
count = 10      # ← まずは「10」にしてみてください

# 合計を計算
total = price * count
print(f"合計金額は{total}円です。")

# 【ここが判断のポイント】
if total <= wallet:
    if wallet >= 5000:
        print("あなたはVIPですね！")
    # 合計が、お財布のお金「以下」のとき
    change = wallet - total
    print(f"お買い上げありがとうございます！お釣りは{change}円です。")
else:
    # そうじゃないとき（お金が足りないとき）
    short = total - wallet
    print(f"お金が足りません！あと{short}円足りないよ。")