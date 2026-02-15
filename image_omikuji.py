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

        # 画像ファイルパスの定義
        self.omikuji_images = {
            "大吉": "images/daikichi_image_200_150.png",
            "中吉": "images/chukichi_image.png",
            "小吉": "images/syokichi_image.png",
            "凶": "images/kyo_image.png"
        }
        self.prize_images = {
            "大吉": "images/choco_image.png",
            "中吉": "images/hankerchi_image.png",
            "小吉": "images/pen_image.png",
            "凶": "images/tea_image.png"
        }
        self.prize_items = {
            "大吉": "高級なチョコ",
            "中吉": "お気に入りのハンカチ",
            "小吉": "新しいペン",
            "凶": "温かいお茶"
        }

        # tk.PhotoImageオブジェクトを保持するための辞書
        self.photos = {}
        self.prize_photos = {}

        # 2. GUIの準備
        self.root = tk.Tk()
        self.root.title("クラス版・究極版おみくじ")
        self.root.geometry("550x450")

        # 結果表示用のフレーム（画像を入れる場所）
        self.image_frame = tk.Frame(self.root)
        self.image_frame.pack(pady=20)

        # おみくじ画像表示用のラベル
        self.label_omikuji_image = tk.Label(self.image_frame, text="いらっしゃい！", font=("MS ゴシック", 18), compound="top")
        self.label_omikuji_image.pack(side=tk.LEFT, padx=10)
        # self.label_result = tk.Label(self.root, text="いらっしゃい！", font=("MS ゴシック", 18))
        # self.label_result.pack(pady=20)

        # 景品画像表示用のラベル
        self.label_prize_image = tk.Label(self.image_frame, text="景品はここに表示", font=("MS ゴシック", 12), compound="top")
        self.label_prize_image.pack(side=tk.RIGHT, padx=10)

        self.label_score = tk.Label(self.root, text="", font=("MS ゴシック", 10))
        self.label_score.pack()

        self.button = tk.Button(self.root, text="おみくじを引く", command=self.play, bg="orange")
        self.button.pack(pady=20)

        self.label_play_score = tk.Label(self.root, text="", font=("MS ゴシック", 13))
        self.label_play_score.pack(pady=20)

        # 3. 起動時に過去の記録を読み込む
        self.score_read()
        for res in self.luck:
            self.photos[res] = tk.PhotoImage(file=self.omikuji_images[res])
        self.update_display()   # 最初の表示を更新
        for res in self.luck:
            self.prize_photos[res] = tk.PhotoImage(file=self.prize_images[res])

        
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

        # --- 画像と色の設定 ---
        # 最初に「画像はなし（空）」にリセットするのがコツ！
        # current_image = ""

        if result == "大吉":
            self.root.configure(bg="gold")
            self.button.config(text="おめでとう！！！", bg="red")
            self.label_omikuji_image.config(bg="gold")
            self.label_prize_image.config(bg="gold")
            self.root.bell()
        else:
            self.root.configure(bg="SystemButtonFace")
            self.button.config(text="おみくじを引く", bg="orange")
            self.label_omikuji_image.config(bg="SystemButtonFace")
            self.label_prize_image.config(bg="SystemButtonFace")

        if result == "大吉": 
            self.daikichi_count += 1
            self.play_daikichi += 1
            # 画像を読み込む魔法
            # self.photo = tk.PhotoImage(file="images/daikichi_image_200_150.png")
            # current_image = self.photo
        elif result == "中吉":
            self.chukichi_count += 1
            self.play_chukichi += 1
            # self.photo = tk.PhotoImage(file="images/chukichi_image.png")
            # current_image = self.photo
        elif result == "小吉":
            self.syokichi_count += 1
            self.play_syokichi += 1
            # self.photo = tk.PhotoImage(file="images/syokichi_image.png")
            # current_image = self.photo
        else:
            self.kyo_count += 1
            self.play_kyo += 1
            # self.photo = tk.PhotoImage(file="images/kyo_image.png")
            # current_image = self.photo
            
        # --- 画像の設定と表示 ---
        # 以前使っていた self.photo の代わりに、辞書 self.photosを使って画像を保持します
        omikuji_path = self.omikuji_images[result]
        prize_path = self.prize_images[result]

        # PhotoImage オブジェクトを生成して辞書に保持
        # self.photos[result] = tk.PhotoImage(file=omikuji_path)
        # self.prize_photos[result] = tk.PhotoImage(file=prize_path)
        
        # 表示を更新
        # 以前の表示方式（画像か文字かの１つだけに対応したもの）
        # self.label_result.config(text=f"結果：{result}")
        # おみくじ画像ラベルの更新
        self.label_omikuji_image.config(
            text=f"結果：{result}",
            image=self.photos[result],
            compound="top"
        )

        # 景品画像ラベルの更新
        self.label_prize_image.config(
            text=f"景品ゲット！：{self.prize_items[result]}",
            image=self.prize_photos[result],
            compound="top"
        )

        self.update_display()

        # 保存する特技を呼び出す
        self.score_save(result)


    def run(self):
        self.root.mainloop()

# アプリ起動！
if __name__ == "__main__":
    app = OmikujiApp()
    app.run()