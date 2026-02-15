import requests

# あなたのAPIキーをここに入れる
API_KEY = "cf48b9f520264f22cc72247fa27736f2"
CITY = "Tokyo"  # 好きな都市名（英語）
url = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&lang=ja&units=metric"

try:
    res = requests.get(url, timeout=5)
    data = res.json()

    # 天気の説明（例：空模様）
    weather_desc = data["weather"][0]["description"]
    # 現在の気温
    temp = data["main"]["temp"]

    print(f"今の東京の天気は【{weather_desc}】、気温は【{temp}度】です！")
except Exception as e:
    print(f"エラー：{e}")