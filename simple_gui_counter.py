import tkinter as tk

class CounterApp:
    def __init__(self):
        # 1. データの準備（持ち物）
        self.count = 0

        # 2. 窓の準備（見た目）
        self.root = tk.Tk()
        self.root.geometry("200x150")

        self.label = tk.Label(self.root, text="0回", font=("Arial", 20))
        self.label.pack(pady=20)

        # commandに「self.click」を指定するのがポイント！
        self.button = tk.Button(self.root, text="押してね！", command=self.click)
        self.button.pack()

        # resetボタンをセットする
        self.button_reset = tk.Button(self.root, text="リセット", command=self.reset)
        self.button_reset.pack()

    # 3. 特技：クリックされた時の動き
    def click(self):
        self.count += 1
        self.label.config(text=f"{self.count}回")

    # 4. 実行する魔法
    def run(self):
        self.root.mainloop()

    # 5. リセット
    def reset(self):
        self.count = 0
        self.label.config(text=f"{self.count}回")

# アプリを起動！
app = CounterApp()
app.run()