import random

luck = ["大吉", "中吉", "小吉", "凶"]

# おみくじの結果と、ラッキーアイテムの辞書
# 1. 辞書を作る
lucky_items = {
    "大吉": ["高級なチョコ", 7],
    "中吉": ["お気に入りのハンカチ", 10],
    "小吉": ["新しいペン", 6],
    "凶": ["温かいお茶", 4]
}

# AIからの練習問題(lucky_colorsという辞書を作ってみよう)
lucky_colors = {
    "大吉": ["黄色", "バナナ"],
    "中吉": ["オレンジ", "みかん"],
    "小吉": ["青色", "ブルーベリー"],
    "凶": ["赤色", "イチゴ"] 
}

name = input("名前を教えてください：")
result = random.choice(luck)

# 2. 辞書からアイテムを取り出す
item = lucky_items[result]
item2 = lucky_colors[result]

print(f"{name}さんの結果は【{result}】です！")
print(f"今日のラッキーアイテムは【{item[0]}】で、ラッキーナンバーは【{item[1]}】です。")
print(f"運を上げたい人の開運カラーは【{item2[0]}】で、開運フルーツは【{item2[1]}】だよ。")
