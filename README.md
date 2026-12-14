# render-d.py

Discord Bot と稼働確認用の Flask サーバーを同じプロセスで動かす Render 向けのサンプルです。

## 起動

[Dockerfile](Dockerfile) は Python 3.11 を使用します。Bot のトークンを環境変数 `DISCORD_TOKEN` に設定し、リポジトリのルートで実行します。

```sh
python -m pip install -r requirements.txt
python main.py
```

## 動作確認

| 確認するもの | 確認方法 |
| --- | --- |
| Discord への接続 | [main.py](main.py) のログに `ログインしました` が出る |
| HTTP サーバー | [localhost:8080](http://localhost:8080/) にアクセスすると [keep_alive.py](keep_alive.py) が `I'm alive` を返す |

HTTP サーバーは Discord へのログイン前に起動します。接続の成否はログで確認してください。
