import tkinter as tk
import random
import datetime
import os

# --- データの準備 ---
luck = ["大吉", "中吉", "小吉", "凶"]
lucky_items = {
    "大吉": ["高級なチョコ", 7], "中吉": ["お気に入りのハンカチ", 10],
    "小吉": ["新しいペン", 6], "凶": ["温かいお茶", 4]
}
lucky_colors = {
    "大吉": ["黄色", "バナナ"], "中吉": ["オレンジ", "みかん"],
    "小吉": ["青色", "ブルーベリー"], "凶": ["赤色", "イチゴ"]
}

# 通算記録用の変数
history_total = 0
history_daikichi = 0
history_chukichi = 0
history_syokichi = 0
history_kyo = 0

# --- 関数；過去の記録を読み込む ---
def score_read():
    global history_total, history_daikichi, history_chukichi, history_syokichi, history_kyo
    if os.path.exists("omikuji_log.txt"):
        with open("omikuji_log.txt", mode="r", encoding="utf-8") as f:
            for line in f:
                if "おみくじを【" in line:
                    history_total += int(line.split("【")[1].split("回")[0])
                if "大吉は【" in line:
                    history_daikichi += int(line.split("【")[1].split("】回")[0])
                if "中吉は【" in line:
                    history_chukichi += int(line.split("【")[1].split("】回")[0])
                if "小吉は【" in line:
                    history_syokichi += int(line.split("【")[1].split("】回")[0])
                if "凶は【" in line:
                    history_kyo += int(line.split("【")[1].split("】回")[0])

# --- 関数：おみくじを引く（ボタンが押された時） ---
def play():
    # おみくじを引く
    result = random.choice(luck)
    item = lucky_items[result]
    color = lucky_colors[result]

    # 結果によって色を変える
    if result == "大吉":
        bg_color = "red"; fg_color = "yellow"
    elif result == "中吉":
        bg_color = "pink"; fg_color = "black"
    elif result == "小吉":
        bg_color = "purple"; fg_color = "white"
    else:
        bg_color = "gray"; fg_color = "black"

    # ウィンドウとすべてのラベルの色を一気に変える
    root.config(bg=bg_color)
    label_result.config(text=f"結果は【{result}】です！", bg=bg_color, fg=fg_color)
    label_item.config(text=f"ラッキーアイテム：{item[0]} / ナンバー：{item[1]}", bg=bg_color)
    label_color.config(text=f"ラッキーカラー：{color[0]} / フルーツ：{color[1]}", bg=bg_color)

    

    # 通算のカウントを1増やす（+= を使う！）
    global history_total, history_daikichi, history_chukichi, history_syokichi, history_kyo
    history_total += 1
    if result == "大吉": 
        history_daikichi += 1
    elif result == "中吉":
        history_chukichi += 1
    elif result == "小吉":
        history_syokichi += 1
    else: 
        history_kyo += 1

    # 通算成績の表示（ここも背景に合わせる）
    label_total.config(text=f"通算【{history_total}】回引きました", bg=bg_color)
    label_counts.config(text=f"大吉：{history_daikichi} 中吉：{history_chukichi} 小吉：{history_syokichi} 凶：{history_kyo}", bg=bg_color)

    # ログへの書き込み（数字は半角の１にします）
    now = datetime.datetime.now()
    time_str = now.strftime("%Y/%m%d %H:%M:%S")
    with open("omikuji_log.txt", mode="a", encoding="utf-8") as f:
        f.write(f"【記録日時：{time_str}】\n")
        f.write(f"おみくじを【1回引きました。】\n")    # 毎回１回分として保存
        f.write(f"{result}は【1】回出ました。\n")
        f.write("---------------------------------------------------\n")

# --- GUIの組み立て ---
root = tk.Tk()
root.title("超豪華おみくじアプリ")
root.geometry("600x700")

# 1, タイトル
title_label = tk.Label(root, text="★ 運勢占いアプリ ★", font=("MS ゴシック", 24, "bold"))
title_label.pack(pady=30)

# 2. 【今の結果を表示する箱】（枠線をつけて少し目立たせる）
result_frame = tk.LabelFrame(root, text=" 今日の運勢 ", font=("MS ゴシック", 12), padx=20, pady=20)
result_frame.pack(pady=10)

label_result = tk.Label(result_frame, text="何が出るかな？", font=("MS ゴシック", 18, "bold"))
label_result.pack(pady=5)
label_item = tk.Label(result_frame, text="", font=("MS ゴシック", 11))
label_item.pack()
label_color = tk.Label(result_frame, text="", font=("MS ゴシック", 11))
label_color.pack()

# 3. 【ボタンエリア】
button = tk.Button(root, text="おみくじを引く！", font=("MS ゴシック", 16, "bold"), 
    command=play, bg="orange", fg="white", width=20, height=2)
button.pack(pady=40)

# 4. 【通算成績を表示する箱】（画面の下の方にまとめる）
history_frame = tk.Frame(root, pady=20)
history_frame.pack(side="bottom", fill="x")     # 画面の一番下に固定

tk.Label(history_frame, text="--- これまでの通算成績 ---", font=("MS ゴシック", 10)).pack()
label_total = tk.Label(history_frame, text="読み込み中...", font=("MS ゴシック", 12))
label_total.pack()
label_counts = tk.Label(history_frame, text="", font=("MS ゴシック", 10))
label_counts.pack()

# 起動した瞬間に過去の記録を読み込んで表示する
score_read()
label_total.config(text=f"通算【{history_total}】回引きました")
label_counts.config(text=f"大吉：{history_daikichi} 中吉；{history_chukichi} 小吉：{history_syokichi} 凶：{history_kyo}")

root.mainloop()