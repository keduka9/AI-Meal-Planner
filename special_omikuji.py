import random

# おみくじの結果リスト
luck = ["大吉", "中吉", "小吉", "凶"]

# ランダムに選ぶ
result = random.choice(luck)

print (f"結果は... {result} です！")

# 【ここがポイント！】もし大吉だったら・・・
if result == "大吉":
    print("すごーーーい！今日は最高の一日になりますよ！🌟")
elif result == "凶":
    print("大丈夫！お家でゆっくり過ごせばラッキーが来るかも？🍵")
else:
    print("今日も元気にいってらっしゃい！")

