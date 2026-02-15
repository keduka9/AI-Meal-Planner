import tkinter as tk
import random
import datetime
import os

class OmikujiApp:
    def __init__(self):
        # 1. データの準備
        self.luck = ["大吉", "中吉", "小吉", "凶"]
        self.total_count = 0
        self.daikichi_count = 0
        self.chukichi_count = 0
        self.syokichi_count = 0
        self.kyo_count = 0

        # 今のプレイスコアを一時的に保存する変数を準備
        self.play_count = 0
        self.play_daikichi = 0
        self.play_chukichi = 0
        self.play_syokichi = 0
        self.play_kyo = 0

        # 2. GUIの準備
        self.root = tk.Tk()
        self.root.title("クラス版・究極版おみくじ")
        self.root.geometry("500x400")

        self.label_result = tk.Label(self.root, text="いらっしゃい！", font=("MS ゴシック", 18))
        self.label_result.pack(pady=20)

        self.label_score = tk.Label(self.root, text="", font=("MS ゴシック", 10))
        self.label_score.pack()

        self.button = tk.Button(self.root, text="おみくじを引く", command=self.play, bg="orange")
        self.button.pack(pady=20)

        self.label_play_score = tk.Label(self.root, text="", font=("MS ゴシック", 13))
        self.label_play_score.pack(pady=20)

        # 3. 起動時に過去の記録を読み込む
        self.score_read()
        self.update_display()   # 最初の表示を更新

    def score_read(self):
        """ファイルを読み込んで自分自身のカウントを増やす特技"""
        if os.path.exists("omikuji_log.txt"):
            with open("omikuji_log.txt", mode="r", encoding="utf-8") as f:
                for line in f:
                    try:
                        if "おみくじを【" in line:
                            self.total_count += int(line.split("【")[1].split("回")[0])
                        if "大吉は【" in line:
                            self.daikichi_count += int(line.split("【")[1].split("】回")[0])
                        if "中吉は【" in line:
                            self.chukichi_count += int(line.split("【")[1].split("】回")[0])
                        if "小吉は【" in line:
                            self.syokichi_count += int(line.split("【")[1].split("】回")[0])
                        if "凶は【" in line:
                            self.kyo_count += int(line.split("【")[1].split("】回")[0])
                    except:
                        continue
    
    def score_save(self, result):
        """今の結果をファイルに保存する特技"""
        now = datetime.datetime.now()
        time_str = now.strftime("%Y/%m/%d %H:%M:%S")
        with open("omikuji_log.txt", mode="a", encoding="utf-8") as f:
            f.write(f"【記録日時：】{time_str}\n")
            f.write(f"おみくじを【1回引きました。】\n")
            f.write(f"{result}は【1】回出ました。\n")
            f.write("---------------------------------------------------------------------------\n")
    
    def update_display(self):
        """画面の表示を最新の状態にする特技"""
        self.label_score.config(text=f"【これまでの全記録】 {self.total_count}回（大吉：{self.daikichi_count} 中吉：{self.chukichi_count} 小吉：{self.syokichi_count} 凶：{self.kyo_count}）")
        self.label_play_score.config(text=f"【今回の記録】 {self.play_count}回（大吉：{self.play_daikichi} 中吉：{self.play_chukichi} 小吉：{self.play_syokichi} 凶：{self.play_kyo}）")

    def play(self):
        """ボタンが押された時の動き"""
        result = random.choice(self.luck)

        # 自分のデータを更新
        self.total_count += 1
        self.play_count += 1
        if result == "大吉": 
            self.daikichi_count += 1
            self.play_daikichi += 1
        elif result == "中吉":
            self.chukichi_count += 1
            self.play_chukichi += 1
        elif result == "小吉":
            self.syokichi_count += 1
            self.play_syokichi += 1
        else:
            self.kyo_count += 1
            self.play_kyo += 1

        # 表示を更新
        self.label_result.config(text=f"結果：{result}")
        self.update_display()

        # 今のプレイを表示

        # 保存する特技を呼び出す
        self.score_save(result)

    def run(self):
        self.root.mainloop()

# アプリ起動！
if __name__ == "__main__":
    app = OmikujiApp()
    app.run()