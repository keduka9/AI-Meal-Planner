import requests

# 1. 情報を取ってきたい場所（URL）
url = "https://api.adviceslip.com/advice"

# 2. Webサイトに「リクエスト（お願い）」を送る
response = requests.get(url)

# 3. もらった情報を「JSON」として読み込む（ここで辞書になります！）
data = response.json()

# 4. 中身を表示してみる
advice = data["slip"]["advice"]
print(f"Webからのアドバイス：{advice}")