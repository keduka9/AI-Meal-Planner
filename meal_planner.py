import tkinter as tk
import random
import os
import json
import datetime
import requests
from tkinter import messagebox
from dotenv import load_dotenv  # 追加
from openai import OpenAI

# .envファイルから鍵を読み込む
load_dotenv()

class MealPlannerApp:
    def __init__(self):
        # 直接書かずに、パソコンの設定（環境変数）から取り出す
        api_key = os.getenv("OPENAI_API_KEY")
        # OpenAIキーの設定
        self.client = OpenAI(api_key=api_key)

        # 窓の準備
        self.root = tk.Tk()
        self.root.title("AI献立マネージャー")
        self.root.geometry("600x600")

        # GUI部品の配置
        tk.Label(self.root, text="🍳 AI献立マネージャー", font=("MS ゴシック", 20, "bold")).pack(pady=20)
        
        # 1. 食材入力
        tk.Label(self.root, text="冷蔵庫にある食材を教えてください：", font=("MS ゴシック", 11)).pack()
        self.entry_ingredients = tk.Entry(self.root, width=50, font=("MS ゴシック", 12))
        self.entry_ingredients.pack(pady=10)
        self.entry_ingredients.insert(0, "鶏肉, キャベツ")

        # 2. 気分選択（枠で囲んで見やすくする）
        feeling_frame = tk.LabelFrame(self.root, text=" 今日の気分は？ ", padx=20, pady=20)
        feeling_frame.pack(pady=10)

        self.feeling = tk.StringVar(value="がっつり食べたい")
        # command=self.show_selectionを消すと、ボタンを押した時にレシピが消えなくなｒます
        tk.Radiobutton(feeling_frame, text="がっつり食べたい", variable=self.feeling, value="がっつり食べたい").pack(
            side=tk.LEFT, padx=10)
        rb2 = tk.Radiobutton(feeling_frame, text="ヘルシーがいい", variable=self.feeling, value="ヘルシーがいい").pack(
            side=tk.LEFT, padx=10)

        # 削除するためのJSONのレシピの番号を格納する変数
        self.current_index = None

        # 3. 相談ボタン（一番目立つように）
        self.button = tk.Button(self.root, text="今日の献立を相談する", command=self.get_recipe,
                        bg="#4CAF50", fg="white", font=("MS ゴシック", 12, "bold"))
        self.button.pack(pady=20)

        self.current_recipe = "" # ★今表示されているレシピを覚えてく箱

        # --- 保存ボタンの追加 ---
        self.save_button = tk.Button(self.root, text="⭐ レシピを保存する", command=self.save_recipe,
                            bg="#FFD700", font=("MS ゴシック", 11, "bold"))
        self.save_button.pack(pady=5)
        # 最初は保存するものがないので無効にしておく（オプション）
        self.save_button.config(state=tk.DISABLED)

        # お気に入り復活ボタン（色は青系などにすると区別しやすいです）
        self.load_button = tk.Button(self.root, text="🍱 保存した中からランダムに選ぶ",
                                    command=self.load_random_favorite,
                                    bg="#87CEEB", font=("MS ゴシック", 11))
        self.load_button.pack(pady=5)

        # 検索ボタン
        self.search_button = tk.Button(self.root, text="🔍 お気に入りから食材で探す",
                                        command=self.search_recipe,
                                        bg="#98FB98", font=("MS ゴシック", 11))
        self.search_button.pack(pady=5)

        # 削除ボタン
        self.delete_button = tk.Button(self.root, text="お気に入りから削除",
                                        command=self.delete_recipe,
                                        state=tk.DISABLED,
                                        bg="red", font=("MS ゴシック", 11))
        self.delete_button.pack(pady=5)



        # 結果表示ラベル
        # レシピ表示用の枠も作っちゃいましょう
        result_frame = tk.LabelFrame(self.root, text="AIからの提案レシピ ")
        result_frame.pack(pady=10, padx=20, fill="both", expand=True)

        self.label_result = tk.Label(result_frame, text="ここにレシピが出ます", font=("MS ゴシック", 11),
                                    justify="left", wraplength=500)
        self.label_result.pack(pady=20, padx=20)


    def get_recipe(self):
        ingredients = self.entry_ingredients.get()
        if not ingredients:
            return
        
        self.label_result.config(text="AIが考え中...")
        self.root.update()

        try:
            prompt = (f"あなたは家庭料理のプロです。食材「{ingredients}」を使って15分で作れる献立を１つ提案してください。"
                    f"構成は【料理名】、簡単な【材料】、今日の【気分】は{self.feeling.get()}を考慮したレシピを、"
                    f"3行以内の【作り方】でお願いします。")

            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=400
            )

            recipe = response.choices[0].message.content.strip()
            self.label_result.config(text=recipe)

            # ★ ここでレシピを「一時保存」し、保存ボタンを使えるようにする
            self.current_recipe = recipe
            self.save_button.config(state=tk.NORMAL)

            # 献立を相談した後、削除ボタンが有効になっていると、
            # 間違って削除ボタンを押して新しいレシピを削除するリスクがあるのを修正する
            self.current_index = None                       # インデックスをリセット
            self.delete_button.config(state=tk.DISABLED)    # 削除ボタンを無効にする
        except Exception as e:
            self.label_result.config(text=f"エラー：{e}")

    def save_recipe(self):
        """表示中のレシピをJSONファイルに追記保存する特技"""
        if not self.current_recipe:
            return
        
        filename = "favorite_recipes.json"
        now = datetime.datetime.now().strftime("%Y%m%d %H:%M:%S")

        # 1. まずは今の保存内容を読み込む
        recipes_list = []
        if os.path.exists(filename):
            with open(filename, "r", encoding="utf-8") as f:
                recipes_list = json.load(f)

        # 2. 新しいレシピをリストに追加する
        new_data = {
            "data": now,
            "ingredients": self.entry_ingredients.get(),
            "feeling": self.feeling.get(),
            "recipe": self.current_recipe
        }
        recipes_list.append(new_data)

        # 3. まるごと保存する
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(recipes_list, f, ensure_ascii=False, indent=4)

        messagebox.showinfo("成功", "お気に入りレシピ帳に保存しました！")
        self.save_button.config(state=tk.DISABLED)  # 2回保存できないようにする

    def load_random_favorite(self):
        """保存されたレシピの中からランダムに１つ表示する特技"""
        filename = "favorite_recipes.json"

        # 1. ファイルがあるかチェック
        if not os.path.exists(filename):
            messagebox.showinfo("お知らせ", "まだ保存されたレシピがありません。")
            return
        
        # 2. JSONを読み込む
        with open(filename, "r", encoding="utf-8") as f:
            recipes_list = json.load(f)

        # 3. 中身が空っぽじゃないかチェック
        if not recipes_list:
            messagebox.showinfo("お知らせ", "お気に入りリストが空です。")
            return
        
        # 4. リストの中からランダムに１つ選ぶ（おみくじと同じ）
        chosen = random.choice(recipes_list)

        # 削除機能の準備
        self.current_index = recipes_list.index(chosen)     # JSONレシピの何番目かを覚える
        self.delete_button.config(state=tk.NORMAL)          # 削除ボタンを押せるようにする

        # 5. 画面に表示する（保存日や食材も添えるとわかりやすいです）
        # ※ JSONのキーが「data」だったので、それに合わせます
        display_text = (f"⭐ 【保存済みレシピを復活！】\n"
                        f"保存日： {chosen['data']}\n"
                        f"気分： {chosen['feeling']}\n"
                        f"----------------------------\n"
                        f"{chosen['recipe']}")
        
        self.label_result.config(text=display_text)

        # 既に保存されているものなので、保存ボタンは無効にしておきます
        self.save_button.config(state=tk.DISABLED)

    def delete_recipe(self):
        """今表示されているレシピをお気に入りから削除する特技"""
        if not messagebox.askyesno("確認", "このレシピをお気に入りから削除しますか？"):
            return
        
        filename = "favorite_recipes.json"

        # 1. 読み込む
        with open(filename, "r", encoding="utf-8") as f:
            recipes_list = json.load(f)

        # 2. メモしておいた番号のデータを消す
        recipes_list.pop(self.current_index)

        # 3. 上書き保存する
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(recipes_list, f, ensure_ascii=False, indent=4)

        messagebox.showinfo("完了", "削除しました。")
        self.label_result.config(text="削除しました")
        self.delete_button.config(state=tk.DISABLED)

    def search_recipe(self):
        """入力された食材が含まれるレシピをお気に入りから探す特技"""
        keyword = self.entry_ingredients.get()      # 入力された文字を取得
        if not keyword:
            messagebox.showinfo("お知らせ", "検索したい食材を入力ボックスに入れてください。")
            return
        
        filename = "favorite_recipes.json"
        if not os.path.exists(filename):
            return
        
        # 1. データを読み込む
        with open(filename, "r", encoding="utf-8") as f:
            all_recipes = json.load(f)

        # 2. 絞り込み（キーワードが含まれるものを探す）
        # 「in」を使って、キーワードが入っているか１つずつチェックします
        results = []
        for r in all_recipes:
            if keyword in r['ingredients'] or keyword in r['recipe']:
                results.append(r)

        # 3. 結果を表示
        if results:
            # 見つかった中から、とりあえず1つ目を表示（ランダムでもOK）
            chosen = results[0]

            # 削除ボタンが正しく動くように、元のリストでの番号を探しておく
            self.current_index = all_recipes.index(chosen)
            self.delete_button.config(state=tk.NORMAL)

            display_text = (f"🔍【「{keyword}」の検索結果：{len(results)}件】\n"
                            f"保存日：{chosen['data']}\n"
                            f"--------------------------\n"
                            f"{chosen['recipe']}")
            self.label_result.config(text=display_text)
            self.save_button.config(state=tk.DISABLED)
        else:
            messagebox.showinfo("検索結果", f"「{keyword}」が含まれるレシピは見つかりませんでした。")

    # show_selectionは、おみくじの「ベル」だけ鳴らすように変えても面白いですね！
    def show_selection(self):
        self.root.bell()

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = MealPlannerApp()
    app.run()