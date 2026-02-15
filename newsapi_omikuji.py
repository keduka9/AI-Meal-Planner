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
        self.root.geometry("750x550")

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

        # 為替表示用のラベル
        self.label_exchange = tk.Label(self.root, text="為替：取得中...", font=("MS ゴシック", 11))
        self.label_exchange.pack(pady=5)

        # 天気表示用のラベル
        self.label_weather = tk.Label(self.root, text="天気：取得中...", font=("MS ゴシック", 10))
        self.label_weather.pack(pady=2)

        # お天気ボーナスコメント用のラベル
        self.label_weather_bonus = tk.Label(self.root, text="", font=("MS ゴシック", 11, "bold"), fg="blue")
        self.label_weather_bonus.pack(pady=5)

        # ニュース表示用のラベル（wraplengthで自動改行するように設定）
        self.label_news = tk.Label(self.root, text="ニュース：取得中...", font=("MS ゴシック", 10),
                                    wraplength=500, justify="center")
        self.label_news.pack(pady=10)

        # --- ここからWeb情報の取得 ---
        self.fetch_advice()
        self.root.update()  # 「取得中」の文字を今すぐ画面に反映させる魔法

        # 起動時の読み込みに追加
        self.update_display()
        self.root.update()          
        self.fetch_exchange_rate()
        self.root.update()          
        self.fetch_weather()
        self.root.update()          
        self.fetch_news()
        self.root.update()          # これを追加

    def score_read(self):
        """JSONから通算成績を読み込む"""
        if os.path.exists("omikuji_data.json"):
            with open("omikuji_data.json", "r", encoding="utf-8") as f:
                self.history = json.load(f)

    def score_save(self):
        with open("omikuji_data.json", "w", encoding="utf-8") as f:
            json.dump(self.history, f, ensure_ascii=False, indent=4)

    def write_txt_log(self, result, advice, rate_text, weather_info, news_title):    # rate_text も受け取るように変更
        """これまで通りのTXTログも歴史として残す（オプション）"""
        now = datetime.datetime.now()
        time_str = now.strftime("%Y/%m/%d %H:%M:%S")
        with open("omikuji_lot.txt", "a", encoding="utf-8") as f:
            f.write(f"【{time_str}】\n")
            f.write(f"  結果：{result}\n")
            f.write(f"  助言：{advice}\n")  
            f.write(f"  為替 1ドル：{rate_text}円\n")   # rate_textで為替情報を保存する
            f.write(f"  天気：{weather_info[0]}\n")
            f.write(f"  今日のお天気メッセージ：{weather_info[1]}\n")
            f.write(f"  ニュース：{news_title}\n")
            f.write("--------------------------------------------------------\n")

    def update_display(self):
        """画面の表示を最新の状態にする（通信はしない！）"""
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
            url = "https://api.adviceslip.com/advice"
            res = requests.get(url, timeout=5)
            web_data = res.json()
            advice_en = web_data["slip"]["advice"]
            self.label_web_advice.config(text=f"【Global Advice】\n{advice_en}")
            return advice_en    # ここでアドバイスの文字を返す
        except:
            msg = "Keep it simple and keep going!"  # 接続エラー時の予備メッセージ
            self.label_web_advice.config(text=f"【Global Advice】\n{msg}")
            return msg  # エラーの時も文字を返す

    def fetch_exchange_rate(self):
        """Webから現在の1ドルの円相場（数字）を取得する特技"""
        try:
            # 1ドルが世界各国の通貨でいくらかを教えてくれる無料サイト
            url = "https://open.er-api.com/v6/latest/USD"
            res = requests.get(url, timeout=5)
            data = res.json()

            # 辞書の中から「rates」の中の「JPY」という数字を取り出す
            jpy_rate = data["rates"]["JPY"]

            if float(jpy_rate) >= 150.0:
                self.label_exchange.config(fg="red")
            else:
                self.label_exchange.config(fg="black")
            # 小数点が多いと見にくいので、小数点2桁までに整える（例: 145.12）
            formatted_rate = f"{jpy_rate:.2f}"

            self.label_exchange.config(text=f"現在の為替：1ドル = {formatted_rate}円")

            return formatted_rate
        except ValueError:
            # "---.--"の時などは黒文字にする
            self.label_exchange.config(text="現在の為替：1ドル = ---.--円", fg="black")
            return "---.--" # 接続エラー時の表示

    def fetch_weather(self):
        """Webから現在の天気を取得し、ボーナスコメントを返す特技"""
        self.label_weather.config(text="天気；取得中...")   # ユーザーを安心させる
        self.root.update()

        try:
            API_KEY = "cf48b9f520264f22cc72247fa27736f2"
            CITY = "Tokyo"
            url = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&lang=ja&units=metric"
            res = requests.get(url, timeout=5)
            data = res.json()

            desc = data["weather"][0]["description"]    # 天気の説明
            temp = data["main"]["temp"]                 # 気温

            # メッセージ判定
            if "雨" in desc:
                msg = "雨の日は『浄化』の時。小吉でも幸運度は2倍です！"
            elif "晴" in desc:
                msg = "快晴！おみくじの結果がさらに輝きますね！"
            else:
                msg = "落ち着いた空模様。自分を見つめ直す良いチャンスです。"
            
            if temp < 10.0:
                msg += " 外は寒いので暖かくしてくださいね"
            
            # 画面表示用の文字を作る
            weather_text = f"東京の天気：{desc}({temp}度）"
            self.label_weather.config(text=weather_text)
            self.label_weather_bonus.config(text=msg)

            return weather_text, msg    # 天気とコメントを両方返す
        except:
            err_msg = "今日一日、自分らしく過ごしましょう！"
            self.label_weather.config(text=f"天気情報：取得できませんでした")
            self.label_weather_bonus.config(text=err_msg)
            return "不明", err_msg

    def fetch_news(self):
        """Webから最新ニュースを1件取得する特技"""
        self.label_news.config(text="最新ニュースを取得中...")
        self.root.update()
        try:
            API_KEY = "4ddfdcd5e2364fc28d1c02acabd18348"
            # 「ニュース」という言葉で検索
            url = f"https://newsapi.org/v2/everything?q=ニュース&language=jp&pageSize=1&apiKey={API_KEY}"
            res = requests.get(url, timeout=5)
            data = res.json()

            articles = data.get("articles", [])
            if articles:
                title = articles[0]["title"]
                self.label_news.config(text=f"【今日のトピック】\n{title}")
                return title
            else:
                msg = "今日は穏やかな一日のようです。"
                self.label_news.config(text=msg)
                return msg
        except:
            msg = "ニュース：取得できませんでした。"
            self.label_news.config(text=msg)
            return msg

    def play(self):
        """おみくじを引くメインの動き"""
        result = random.choice(["大吉", "中吉", "小吉", "凶"])

        # 1. Webからアドバイスをもらって、一旦「advice_text」という箱に保存する
        advice_text = self.fetch_advice()

        # 2. 為替レートを取得（★をここに追加）
        rate_text = self.fetch_exchange_rate()

        # 天気の情報を取得だけでなく、ここでも表示も更新される！
        weather_info = self.fetch_weather()

        # 最新ニュースを取得
        news_title = self.fetch_news()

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
        
        # 数字の表示を更新
        self.update_display()

        # 6. JSONで最新の合計値を保存
        self.score_save()

        # 7. TXTログにも追記（歴史を残す）
        self.write_txt_log(result, advice_text, rate_text, weather_info, news_title)

    def run(self):
        self.root.mainloop()

    # アプリ起動！
if __name__ == "__main__":
    app = OmikujiApp()
    app.run()