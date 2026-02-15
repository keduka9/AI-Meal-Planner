import tkinter as tk
import random
import os
import json
import datetime
import requests
from tkinter import messagebox

class OmikujiApp:
    def __init__(self):
        # 1. データの準備（辞書を１つにまとめる）
        self.luck = ["大吉", "中吉", "小吉", "凶"]
        self.history = {"total": 0, "daikichi": 0, "chukichi": 0, "syokichi": 0, "kyo": 0}

        # 今回のプレイスコア（起動中の記録）も準備
        self.play_count = 0
        self.play_daikichi = 0
        self.play_chukichi = 0
        self.play_syokichi = 0
        self.play_kyo = 0

        # 画像やアイテムの辞書はこれまで通り準備
        self.prize_items = {
            "大吉": "高級なチョコ", "中吉": "お気に入りのハンカチ", "小吉": "新しいペン", "凶": "温かいお茶"
        }

        # 2. 過去のJSONを読み込む
        self.score_read()

        # ... GUIの準備などは同じ ...
        # 2. GUIの準備
        self.root = tk.Tk()
        self.root.title("クラス版・究極版おみくじ")
        self.root.geometry("550x550")

        # おみくじ画像表示用のラベル
        self.label_omikuji_image = tk.Label(self.root, text="いらっしゃい！", font=("MS ゴシック", 18))
        self.label_omikuji_image.pack(padx=20)

        self.label_score = tk.Label(self.root, text="", font=("MS ゴシック", 10))
        self.label_score.pack()

        self.button = tk.Button(self.root, text="おみくじを引く", command=self.play, bg="orange")
        self.button.pack(pady=20)

        self.reset_button = tk.Button(self.root, text="通算成績リセット", command=self.reset_history, bg="#cccccc")
        self.reset_button.pack(pady=10)

        self.label_play_score = tk.Label(self.root, text="", font=("MS ゴシック", 13))
        self.label_play_score.pack(pady=20)

        self.label_web_advice = tk.Label(self.root, text="Webからアドバイスを取得中...", font=("MS ゴシック", 13))
        self.label_web_advice.pack(pady=20)

        # --- ここからWeb情報の取得 ---
        self.fetch_advice()
        self.root.update()  # 「取得中」の文字を今すぐ画面に反映させる魔法

        try:
            url = "http://api.adviceslip.com/advice"
            res = requests.get(url, timeout=5)
            web_data = res.json()
            advice_en = web_data["slip"]["advice"]
            self.label_web_advice.config(text=f"【Global Advice】\n{advice_en}")
        except:
            self.label_web_advice.config(text="Webアドバイス：今日は自分を信じて！")

        # 最初の表示を更新
        self.update_display()

    def score_read(self):
        """JSONから通算成績を読み込む"""
        if os.path.exists("omikuji_data.json"):
            with open("omikuji_data.json", "r", encoding="utf-8") as f:
                self.history = json.load(f)

    def score_save(self):
        with open("omikuji_data.json", "w", encoding="utf-8") as f:
            json.dump(self.history, f, ensure_ascii=False, indent=4)

    def write_txt_log(self, result, advice):    # advice も受け取るように変更
        """これまで通りのTXTログも歴史として残す（オプション）"""
        now = datetime.datetime.now()
        time_str = now.strftime("%Y/%m/%d %H:%M:%S")
        with open("omikuji_lot.txt", "a", encoding="utf-8") as f:
            f.write(f"【{time_str}】\n")
            f.write(f"  結果：{result}\n")
            f.write(f"  助言：{advice}\n")  # アドバイスを書き込む
            f.write("--------------------------------------------------------\n")

    def update_display(self):
        """画面の表示を最新の状態にする（シングルクォーテーションに修正）"""
        self.label_score.config(text=f"【これまでの全記録】 {self.history['total']}回"
                                f"（大吉：{self.history['daikichi']} 中吉：{self.history['chukichi']} "
                                f"小吉：{self.history['syokichi']} 凶：{self.history['kyo']}）")
        self.label_play_score.config(text=f"【今回の記録】 {self.play_count}回"
                                f"（大吉：{self.play_daikichi} 中吉：{self.play_chukichi} "
                                f"小吉：{self.play_syokichi} 凶：{self.play_kyo}）")

    def reset_history(self):
        """通算成績を0に戻す特技"""
        # 1. 「本当に消す？」と確認画面を出す
        answer = messagebox.askyesno("確認", "これまでの通算成績をすべて消去しますか？")

        # 2. 「はい(True)」が選ばれたら消去する
        if answer is True:
            # データを0に戻す
            self.history = {"total": 0, "daikichi": 0, "chukichi": 0, "syokichi": 0, "kyo": 0}
            # JSONファイルも最新の状態（0の状態）で上書き保存する
            self.score_save()
            # 画面を更新する
            self.update_display()
            messagebox.showinfo("完了", "リセットしました！")

    # --- 新しい特技を作る ---
    def fetch_advice(self):
        """Webからアドバイスを拾ってくる特技"""
        self.label_web_advice.config(text="世界からアドバイスを取得中...")
        self.root.update()
        try:
            url = "http://api.adviceslip.com/advice"
            res = requests.get(url, timeout=5)
            web_data = res.json()
            advice_en = web_data["slip"]["advice"]
            self.label_web_advice.config(text=f"【Global Advice】\n{advice_en}")
            return advice_en    # ここでアドバイスの文字を返す
        except:
            msg = "Keep it simple and keep going!"  # 接続エラー時の予備メッセージ
            self.label_web_advice.config(f"【Global Advice】/n{msg}")
            return msg  # エラーの時も文字を返す

    def play(self):
        """おみくじを引くメインの動き"""
        # 1. 運勢を決める
        result = random.choice(["大吉", "中吉", "小吉", "凶"])

        # 2. Webからアドバイスをもらって、一旦「advice_text」という箱に保存する
        advice_text = self.fetch_advice()

        # 3. データの更新（通算成績）
        self.history["total"] += 1
        if result == "大吉": self.history["daikichi"] += 1
        elif result == "中吉": self.history["chukichi"] += 1
        elif result == "小吉": self.history["syokichi"] += 1
        else: self.history["kyo"] += 1

        # 4. 今回の記録の更新（変数）
        self.play_count += 1
        if result == "大吉": self.play_daikichi += 1
        elif result == "中吉": self.play_chukichi += 1
        elif result == "小吉": self.play_syokichi += 1
        else: self.play_kyo += 1

        # 5. 表示を更新
        self.label_omikuji_image.config(text=f"結果：{result}\n景品：{self.prize_items[result]}")
        self.update_display()

        # Webからのアドバイスを更新
        # self.fetch_advice()

        # 6. JSONで最新の合計値を保存
        self.score_save()

        # 7. TXTログにも追記（歴史を残す）
        self.write_txt_log(result, advice_text)

    def run(self):
        self.root.mainloop()

    # アプリ起動！
if __name__ == "__main__":
    app = OmikujiApp()
    app.run()
