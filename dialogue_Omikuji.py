import random

luck = ["大吉", "中吉", "小吉", "凶"]
daikichi_count = 0

# 名前を聞く魔法
name = input("あなたの名前を教えてください：")
print(f"こんにちは、{name}さん！おみくじを引きますね。")

# 回数を聞く魔法（inputは「文字」として受け取るので、int()で「数字」に変えるのがコツ）
count_str = input("何回引きたいですか？：")
count = int(count_str)

for i in range(count):
    result = random.choice(luck)

    print(f"{i+1}回目：結果は{result}です。")

    if result == "大吉":
        print("今年は良い年になりますよ！")
        daikichi_count += 1
    elif result == "中吉":
        print("去年よりもツイてるかもしれませんね！")
    elif result == "小吉":
        print("現状維持も大事です。")
    else:
        print("まぁまぁキツい一年になる覚悟をもちましょう。")

if daikichi_count > 0:
    print(f"{name}さん 大吉は全部で{daikichi_count}回出ましたよ！")
else:
    print(f"{name}さん 残念ですが、大吉は出ませんでした...")