# 「say_hello」という名前の魔法を登録するよ
def say_hello(name):
    print(f"こんにちは、{name}さん！")
    print("今日もプログラミングを楽しみましょう。")

# --- ここまでは「魔法を教えた」だけ。まだ動きません ---

# 魔法を使うときは、名前を呼ぶだけ！
say_hello("たろう")
say_hello("はなこ")

# さっき作った「2の段」のプログラムを、「何段でも出せる魔法のマシン」に改造してみましょう！

def kuku(dan):
    print(f"--- {dan}の段をはじめるよ！ ---")
    for i in range(1, 10):
        print(f"{dan} × {i} = {dan * i}")

# 好きな段を呼び出してみよう！
kuku(3)
kuku(7)

# 「結果を返してくれる」魔法（return）
# 魔法には、実行して終わるだけでなく、**「結果を届けてくれる」**タイプもあります。
# レジの計算を関数にしてみましょう。

def check_money(price, count, wallet):
    total = price * count
    if total <= wallet:
        return wallet - total   # お釣りを「返す」
    else:
        return "足りないよ"     # メッセージを「返す」
    
# 魔法を使って、結果を「oturi」という箱に入れる
oturi = check_money(120, 5, 1000)
print(f"結果は：{oturi}")

# 問題：
# 「体温をチェックする魔法」を作ってみてください。

# 1. 関数名は check_fever(name, temp)にする
# 2. もし temp（体温）が 37.5度以上だったら、
#   **「（名前さん、熱があります！休んでください）」**とJ表示する。
# 3. そうでなければ、**「(name)さん、元気ですね！いってらっしゃい」**と表示する

# 作ったら、自分の名前と体温を入れて魔法を呼び出してみてください！

def check_fever(name, temp):
    if temp >= 37.5:
        print(f"{name}さん、熱があります！休んでください")
    else:
        print(f"{name}さん、元気ですね！いってらっしゃい")

check_fever("毛塚", 36.5)