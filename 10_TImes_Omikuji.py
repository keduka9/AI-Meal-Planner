import random

luck = ["大吉", "中吉", "小吉", "凶"]
daikichi_count = 0

for i in range(10):
    result = random.choice(luck) 

    # 何回目かを表示するとわかりやすい！
    print(f"{i+1}回目：結果は {result} です。")

    # ここにif文を書いて「大吉」のときのメッセージを作ってみよう！
    if result == "大吉":
        # ここに特別なメッセージを書く
        print("今年は良い年になりますよ！")
        daikichi_count += 1
    elif result == "中吉":
        print("去年よりもツイてるかもしれませんね！")
    elif result == "小吉":
        print("現状維持も大事です。")
    else:
        print("まぁまぁキツい一年になる覚悟をもちましょう。")

print(f"大吉は全部で{daikichi_count}回出ました！")