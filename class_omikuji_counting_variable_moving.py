import tkinter as tk
import random

class OmikujiApp:
    def __init__(self):
        # データ
        self.luck = ["大吉", "中吉", "小吉", "凶"]

        # カウント用の変数（自分自身のポケット）
        self.total_count = 0
        self.daikichi_count = 0

        # GUI
        self.root = tk.Tk()
        self.root.title("クラス版カウント付きおみくじ")
        self.root.geometry("400x300")

        self.label_result = tk.Label(self.root, text="いらっしゃい！", font=("MS ゴシック", 18))
        self.label_result.pack(pady=20)

        self.label_score = tk.Label(self.root, text="通算：0回", font=("MS ゴシック", 10))
        self.label_score.pack()

        self.button = tk.Button(self.root, text="おみくじを引く", command=self.play)
        self.button.pack(pady=20)

    def play(self):
        result = random.choice(self.luck)

        # カウントを増やす
        self.total_count += 1
        if result == "大吉":
            self.daikichi_count += 1

        # 表示を更新
        self.label_result.config(text=f"結果； {result}")
        self.label_score.config(text=f"通算； {self.total_count}回（大吉：{self.daikichi_count}回）")

    def run(self):
        self.root.mainloop()

app = OmikujiApp()
app.run()