import random   # 「ランダム」というん前の魔法の道具箱を借りるよ

# おみくじの結果をリストにする
luck = ["大吉", "中吉", "吉", "小吉", "凶"]

# おみくじの改造をしてみる
luck_revised = ["Excellent luck", "good fortune", "Regular fortune",
                "Slight prosperity", "Bad luck"]

# リストの中から１つを勝手に選んでもらう
result = random.choice(luck_revised)

print("今日のみんなの運勢は...")
print(result)