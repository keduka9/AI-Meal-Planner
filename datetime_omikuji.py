import datetime,random

# 【標準】リストや辞書は、何度も作らなくていいのでループの外に書くのがコツ！
luck = ["大吉", "中吉", "小吉", "凶"]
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

# 名前をループの外で聞く
name = input("名前を教えてください：")

# トータル数のカウント用の変数を初期化
total_omikuji_nam = 0
total_daikichi = 0
total_chukichi = 0
total_syokichi = 0
total_kyo = 0

# --- ここからがループ ---
play_again = "y"

while play_again == "y":
    # 1. おみくじを引く
    # 2. 辞書からアイテムを取り出す
    # 3. 結果を表示する

    # 2. 辞書からアイテムを取り出す
    result = random.choice(luck)
    item = lucky_items[result]
    item2 = lucky_colors[result]

    print(f"{name}さんの結果は【{result}】です！")
    print(f"今日のラッキーアイテムは【{item[0]}】で、ラッキーナンバーは【{item[1]}】です。")
    print(f"運を上げたい人の開運カラーは【{item2[0]}】で、開運フルーツは【{item2[1]}】だよ。")
    
    # トータルのカウントを行う
    if result == "大吉":
        total_daikichi += 1
    elif result == "中吉":
        total_chukichi += 1
    elif result == "小吉":
        total_syokichi += 1
    else:
        total_kyo += 1

    # おみくじを引いた数をトータルのカウントにプラスする
    total_omikuji_nam += 1

    # 【最重要！】最後にもう一度聞く
    play_again = input("もう一度引きますか？（y/n）：")

# ループが終わったあとの挨拶
print(f"おみくじを【{total_omikuji_nam}回引きました。】")
if total_daikichi > 0:
    print(f"大吉は【{total_daikichi}】回出ました。すごい運ですね。")
if total_chukichi > 0:
    print(f"中吉は【{total_chukichi}】回出ました。良くも悪くもなく、通常運転です。")
if total_syokichi > 0:
    print(f"小吉は【{total_syokichi}】回出ました。少し、運がたりませんね。")
if total_kyo > 0:
    print(f"凶は【{total_kyo}】回出ました。運が足りないです...")
print("遊んでくれてありがとう！またね。")

# --- ここから「保存の魔法」---
# 1. 時間をゲットする
now = datetime.datetime.now()
time_str = now.strftime("%Y/%m/%d %H:%M:%S")

with open("omikuji_log.txt", mode="a", encoding="utf-8") as f:
    # 2. 最初に時間をご丁寧に書き込む
    f.write(f"【記録日時：{time_str}】\n")

    f.write(f"おみくじを【{total_omikuji_nam}回引きました。】\n")
    if total_daikichi > 0:
        f.write(f"大吉は【{total_daikichi}】回出ました。すごい運ですね。\n")
    if total_chukichi > 0:
        f.write(f"中吉は【{total_chukichi}】回出ました。良くも悪くもなく、通常運転です。\n")
    if total_syokichi > 0:
        f.write(f"小吉は【{total_syokichi}】回出ました。少し、運がたりませんね。\n")
    if total_kyo > 0:
        f.write(f"凶は【{total_kyo}】回出ました。運が足りないです...\n")
    f.write("------------------------------------------------------------------------------------\n")