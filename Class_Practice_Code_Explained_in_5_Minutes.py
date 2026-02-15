# 1. 設計図（クラス）を作る
class Robot:
    # 最初にやる初期設定（名前を覚え、電池を0にする）
    def __init__(self, name):
        self.name = name    # 自分の名前
        self.count = 0      # 自分の挨拶回数

    # 特技：挨拶する
    def hello(self):
        self.count += 1
        print(f"やあ！僕は{self.name}。{self.count}回目の挨拶だよ！")

# 2. 設計図から実体（インスタンス）を作る
my_robot = Robot("ピコ")

# 3. 動かしてみる
my_robot.hello()    # 1回目
my_robot.hello()    # 2回目
