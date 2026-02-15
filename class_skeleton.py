class OmikujiMachine:
    # --- １. 初期設定（ロボットが生まれた瞬間にやる準備） ---
    def __init__(self):
        # 「自分自身（self）」の持ち物としてデータをセットする
        self.history_total = 0
        self.history_daikichi = 0
        # ... 他の変数もここに並べる
    
    # --- ２. 特技（ロボットができる動き） ---
    def score_read(self):
        # ファイルから読み込む処理をここに書く
        # globalを使わなくても「self.history_total」で読み書きできる！
        pass

    def play(self):
        # おみくじを引いて表示する処理をここに書く
        pass
