import requests

print("Webに接続中...")

try:
    # 1. アドバイスをくれるサイト（API）にアクセス
    url = "https://api.adviceslip.com/advice"
    response = requests.get(url, timeout=5) # 5秒待ってダメなら諦める設定

    # 2. もらった情報をJSON（辞書）に変換
    data = response.json()

    # 3. 辞書の中から「アドバイス」だけを抜き出す 
    advice = data["slip"]["advice"]

    print("--- 世界からのアドバイス ---")
    print(advice)
    print("---------------------------")

except Exception as e:
    print(f"エラーが起きました：{e}")
