import tkinter as tk
import random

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

# トータル数のカウント用の変数を初期化
total_omikuji_nam = 0
total_daikichi = 0
total_chukichi = 0
total_syokichi = 0
total_kyo = 0

# --- ここからがループ ---
play_again = "y"


def play():
    # 名前をループの外で聞く
    # name = input("名前を教えてください：")

    # while play_again == "y":
    # 1. おみくじを引く
    # 2. 辞書からアイテムを取り出す
    # 3. 結果を表示する

    global total_omikuji_nam
    global total_daikichi
    global total_chukichi
    global total_syokichi
    global total_kyo

    # 2. 辞書からアイテムを取り出す
    result = random.choice(luck)
    item = lucky_items[result]
    item2 = lucky_colors[result]

    label.config(text=f"結果は【{result}】です！")
    label2.config(text=f"今日のラッキーアイテムは【{item[0]}】で、ラッキーナンバーは【{item[1]}】です。")
    label3.config(text=f"運を上げたい人の開運カラーは【{item2[0]}】で、開運フルーツは【{item2[1]}】だよ。")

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
    # play_again = input("もう一度引きますか？（y/n）：")

    score_output(total_omikuji_nam, total_daikichi, total_chukichi, total_syokichi, total_kyo)
    # score_read()
    # score_save(total_omikuji_nam, total_daikichi, total_chukichi, total_syokichi, total_kyo)

def score_output(total_omikuji_nam, total_daikichi, total_chukichi, total_syokichi, total_kyo):
    label.config(text=f"おみくじを【{total_omikuji_nam}回引きました。】")
    # if total_daikichi > 0:
    #     label2.config(text=f"大吉は【{total_daikichi}】回出ました。すごい運ですね。")
    # if total_chukichi > 0:
    #     label2.config(text=f"中吉は【{total_chukichi}】回出ました。良くも悪くもなく、通常運転です。")
    # if total_syokichi > 0:
    #     label2.config(text=f"小吉は【{total_syokichi}】回出ました。少し、運がたりませんね。")
    # if total_kyo > 0:
    #     label2.config(text=f"凶は【{total_kyo}】回出ました。運が足りないです...")

    label4.config(text=f"大吉が出た合計は【{total_daikichi}回】です！")
    label5.config(text=f"中吉が出た合計は【{total_chukichi}回】です！")
    label6.config(text=f"小吉が出た合計は【{total_syokichi}回】です！")
    label7.config(text=f"凶が出た合計は【{total_kyo}回】です！")
    label8.config(text="遊んでくれてありがとう！またね。")
    

# def score_save(total_omikuji_nam, total_daikichi, total_chukichi, total_syokichi, total_kyo):
#     now = datetime.datetime.now()
#     time_str = now.strftime("%Y/%m/%d %H:%M:%S")

#     with open("omikuji_log.txt", mode="a", encoding="utf-8") as f:
#         # 2. 最初に時間をご丁寧に書き込む
#         f.write(f"【記録日時：{time_str}】\n")

#         f.write(f"おみくじを【{total_omikuji_nam}回引きました。】\n")
#         if total_daikichi > 0:
#             f.write(f"大吉は【{total_daikichi}】回出ました。すごい運ですね。\n")
#         if total_chukichi > 0:
#             f.write(f"中吉は【{total_chukichi}】回出ました。良くも悪くもなく、通常運転です。\n")
#         if total_syokichi > 0:
#             f.write(f"小吉は【{total_syokichi}】回出ました。少し、運がたりませんね。\n")
#         if total_kyo > 0:
#             f.write(f"凶は【{total_kyo}】回出ました。運が足りないです...\n")
#         f.write("------------------------------------------------------------------------------------\n")

# def score_read():
#     # --- ここから「通算記録の読み込み」---
#     history_total_count = 0
#     history_daikichi_count = 0
#     history_chukichi_count = 0
#     history_syokichi_count = 0
#     history_kyo_count = 0


#     if os.path.exists("omikuji_log.txt"):
#         with open("omikuji_log.txt", mode="r", encoding="utf-8") as f:
#             for line in f:
#                 # 「おみくじを【...回】」という行を探す
#                 if "おみくじを【" in line:
#                     # 文字を切り取って数字だけにする魔法
#                     num = line.split("【")[1].split("回")[0]
#                     history_total_count += int(num)

#                 # 「大吉は【...回】」という行を探す
#                 if "大吉は【" in line:
#                     num = line.split("【")[1].split("】回")[0]
#                     history_daikichi_count += int(num)

#                 # 「中吉は【...回】」という行を探す
#                 if "中吉は【" in line:
#                     num = line.split("【")[1].split("】回")[0]
#                     history_chukichi_count += int(num)

#                 # 「小吉は【...回】」という行を探す
#                 if "小吉は【" in line:
#                     num = line.split("【")[1].split("】回")[0]
#                     history_syokichi_count += int(num)

#                 # 「凶は【...回】」という行を探す
#                 if "凶は【" in line:
#                     num = line.split("【")[1].split("】回")[0]
#                     history_kyo_count += int(num)


#         print("=== これまでの通算成績 ===")
#         print(f"これまでに合計【{history_total_count}回】おみくじを引きました。")
#         print(f"大吉が出た合計は【{history_daikichi_count}回】です！")
#         print(f"中吉が出た合計は【{history_chukichi_count}回】です！")
#         print(f"小吉が出た合計は【{history_syokichi_count}回】です！")
#         print(f"凶が出た合計は【{history_kyo_count}回】です！")

#         print("========================")
#     else:
#         print("はじめてのプレイですね！ようこそ！")

root = tk.Tk()
root.title("おみくじアプリ")
root.geometry("900x700")

label = tk.Label(root, text="運勢", font=("MS ゴシック", 12))
label.pack(pady=20)

label2 = tk.Label(root, text="ラッキーアイテムとラッキーナンバーは？", font=("MS ゴシック", 12))
label2.pack(pady=20)

label3 = tk.Label(root, text="開運カラーと開運フルーツは？", font=("MS ゴシック", 12))
label3.pack(pady=20)

label4 = tk.Label(root, text="大吉の回数は？", font=("MS ゴシック", 12))
label4.pack(pady=20)

label5 = tk.Label(root, text="中吉の回数は？", font=("MS ゴシック", 12))
label5.pack(pady=20)

label6 = tk.Label(root, text="小吉の回数は？", font=("MS ゴシック", 12))
label6.pack(pady=20)

label7 = tk.Label(root, text="凶の回数は？", font=("MS ゴシック", 12))
label7.pack(pady=20)

label8 = tk.Label(root, text="ようこそおみくじアプリへ！", font=("MS ゴシック", 12))
label8.pack(pady=20)

button = tk.Button(root, text="おみくじを引く", command=play)
button.pack(pady=20)

# button2 = tk.Button(root, text="トータルスコア", command=score_read)
# button2.pack(pady=100)

# label4 = tk.Label(root, text="大吉の回数は？", font=("MS ゴシック", 12))
# label4.pack(pady=20)

# label5 = tk.Label(root, text="中吉の回数は？", font=("MS ゴシック", 12))
# label5.pack(pady=20)

# label6 = tk.Label(root, text="小吉の回数は？", font=("MS ゴシック", 12))
# label6.pack(pady=20)

# label7 = tk.Label(root, text="凶の回数は？", font=("MS ゴシック", 12))
# label7.pack(pady=20)

# label8 = tk.Label(root, text="これまでの回数は？", font=("MS ゴシック", 12))
# label8.pack(pady=20)

root.mainloop()