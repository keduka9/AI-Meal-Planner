import requests

# 1ドルが各国の通貨でいくらかを教えてくれるサイト
url = "https://open.er-api.com/v6/latest/USD"
res = requests.get(url)
data = res.json()

# 辞書の中から「rates（レート）」の中の「JPY（日本円）」を取り出す
jpy = data["rates"]["JPY"]
print(f"今のドルは {jpy} 円です！")