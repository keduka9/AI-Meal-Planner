import requests

# ここに取得したキー
API_KEY = "4ddfdcd5e2364fc28d1c02acabd18348"
# 日本（country=jp）のトップニュースを取得
url = f"https://newsapi.org/v2/everything?q=ニュース&language=jp&pageSize=5&apiKey={API_KEY}"

res = requests.get(url)
data = res.json()

if data.get("status") == "ok":
    articles = data.get("articles", [])
    if articles:
        # 0番目（最新）のニュースを取得
        first_news_title = articles[0]["title"]
        print(f"【最新ニュース取得成功！】\n{first_news_title}")
    else:
        print("検索結果が0件でした。")
else:
    print(f"エラーが発生しました：{data.get('message')}")