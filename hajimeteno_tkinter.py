import tkinter as tk
import random

# ボタンを押した時に実行される魔法
def fortune():
    luck = ["大吉", "中吉", "小吉","凶"]
    result = random.choice(luck)
    #ラベル（小文字）を書き換える
    label.config(text=f"結果は・・・ {result}！！")


# 1. メインのウィンドウを作る
root = tk.Tk()
root.title("おみくじアプリ")
# ウィンドウの大きさ(300x200のxは英数字のx(エックス)で、四則演算の×(掛ける)ではない)
root.geometry("300x200")    

# 2. 文字を表示する場所（ラベル）を作る
label = tk.Label(root, text="ボタンを押しておみくじを引こう！", font=("MSゴシック", 12))
label.pack(pady=20)     # 画面に配置する（padyは上下の隙間）

# 3. ボタンを作る
button = tk.Button(root, text="おみくじを引く", command=fortune)
button.pack(pady=10)

# 4. 画面を表示し続ける
root.mainloop()

# GUI化で新しく覚えること（これだけ！）
# 1. root = tk.Tk()
#   アプリの「土台」となるウィンドウを作ります。
# 2. label.pack()やbutton.pack():
#   作った部品を「画面にペタッと貼る」作業です。これをしないと画面に現れません。
# 3. commannd=fortune
#   ここが一番重要です。！ボタンに「押されたら、さっき作ったfortuneという関数を実行してね！」
#   と予約を入れます
# 4. root.mainloop():
#   プログラムを「待機状態」にします。これのおかげで、ボタンが押されるのをずっと待ってくれるよ
#   うになります。 