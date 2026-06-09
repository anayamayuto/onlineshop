# Online Shop

PythonとFlaskを使って構築したシンプルなオンラインショップのWebアプリケーションです。

## 機能 (Features)

- ユーザー認証（ログイン・ログアウト機能）
- パスワードのハッシュ化による安全な保存
- ユーザー、商品、注文の管理（SQLiteデータベースを使用）

## 使用技術・ライブラリ (Requirements)

- Python 3
- [Flask](https://flask.palletsprojects.com/)
- [Flask-WTF](https://flask-wtf.readthedocs.io/)
- SQLite3 (データベース)


## 実行方法 (Usage)

1. アプリケーションを起動します:
   ```bash
   python app.py
   ```

2. ブラウザで以下のURLにアクセスします:
   [http://localhost:8080](http://localhost:8080)

3. **【重要】パスワードのハッシュ化について**
   初期化スクリプトで作成されたデフォルトユーザーのパスワードは平文で保存されています。
   アプリ起動後、以下のエンドポイントにアクセスしてパスワードのハッシュ化処理を行ってください。
   [http://localhost:8080/to_hashed_password](http://localhost:8080/to_hashed_password)

