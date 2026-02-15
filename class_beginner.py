class OmikujiMachine:
    # 最初に1回だけやる「セットアップ（初期設定）」
    def __init__(self, owner_name):
        self.name = owner_name  # 自分の「持ち主の名前」を覚える
        self.total = 0          # 自分の「合計回数」を0にする

    # 自分の「特技」
    def play(self):
        self.total += 1         # 自分の「合計回数」を1増やす
        print(f"{self.name}さんがおみくじを引いたよ！")


