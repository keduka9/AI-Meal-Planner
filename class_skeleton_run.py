import tkinter as tk
import random

class OmikujiApp:
    def __init__(self):
        # 1. データの準備（持ち物）
        self.luck = ["大吉", "中吉", "小吉", "凶"]
        self.total = 0
        self.daikichi = 0
        # ... （他のデータも全部 self. をつけてここに書く）

        # 2. GUIの準備（見た目）
        self.root = tk.Tk()
        self.root.title("クラスで作ったおみくじ")

        # 部品を作る（これも self. をつけるとどこでも使える！）
        self.label = tk.Label(self.root, text="準備ＯＫ！")
        self.label.pack()

        self.button = tk.Button(self.root, text="引く", command=self.play)
        self.button.pack()

    # 3. 特技：おみくじ
    def play(self):
        result = random.choice(self.luck)
        self.total += 1     # selfをつければ global はいらない！
        self.label.config(text=f"結果：{result}（通算：{self.total}回）")

    # 4. アプリを起動する魔法
    def run(self):
        self.root.mainloop()

# --- 最後に、設計図から実態を作って動かす ---
app = OmikujiApp()
app.run()