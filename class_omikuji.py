import tkinter as tk
import random
import datetime
import os

class OmikujiApp:
    def __init__(self):
        # 1. データの引っ越し
        self.luck = ["大吉", "中吉", "小吉", "凶"]
        self.lucky_items = {
            "大吉": ["高級なチョコ", 7], "中吉": ["お気に入りのハンカチ", 10],
            "小吉": ["新しいペン", 6], "凶": ["温かいお茶", 4]
        }
        self.lucky_colors = {
            "大吉": ["黄色", "バナナ"], "中吉": ["オレンジ", "みかん"],
            "小吉": ["青色", "ブルーベリー"], "凶": ["赤色", "イチゴ"]
        }

        # カウント用の変数も self. をつけて準備
        self.history_total = 0
        self.history_daikichi = 0
        self.history_chukichi = 0
        self.history_syokichi = 0
        self.history_kyo = 0

        # total用のカウント変数
        self.total_count = 0
        self.total_daikichi = 0
        self.total_chukichi = 0
        self.total_syokichi = 0
        self.total_kyo = 0

        # 2. 見た目（GUI）の準備
        self.root = tk.Tk()
        self.root.title("クラス版おみくじ")
        self.root.geometry("400x300")

        self.label_result = tk.Label(self.root, text="いらしゃい！", font=("MS ゴシック", 16))
        self.label_result.pack(pady=10)

        self.label_item = tk.Label(self.root, text="", font=("MS ゴシック", 12))
        self.label_item.pack(pady=5)

        # ボタンの command には self.play を指定
        self.button = tk.Button(self.root, text="おみくじを引く！", command=self.play)
        self.button.pack(pady=20)

    # 3. 動きの引っ越し
    def play(self):
        # おみくじを引く
        result = random.choice(self.luck)
        item = self.lucky_items[result]
        color = self.lucky_colors[result]    

        # 自分のラベルを書き換える
        self.label_result.config(text=f"結果は【{result}】です。！")
        self.label_item.config(text=f"アイテム：{item[0]} / 色：{color[0]}")

    def run(self):
        self.root.mainloop()

# 実行！
app = OmikujiApp()
app.run()