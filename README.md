# Totonou Website

調味料販売と料理教室開催を行う「Totonou」社の公式ウェブサイト

## 🚀 機能

- 会社紹介ページ
- 調味料商品一覧
- 料理教室情報
- お問い合わせフォーム
- レスポンシブデザイン

## 🛠️ 技術スタック

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Bootstrap 5
- **Database**: SQLite (開発用)

## 📦 インストール

```bash
# 仮想環境作成
python -m venv venv
venv\Scripts\activate  # Windows

# 依存関係インストール
pip install -r requirements.txt

# アプリ起動
python app.py
```

## 🌐 ブラウザでアクセス

http://localhost:5000

## 📁 プロジェクト構造

```
totonou-website/
├── app.py                 # Flaskアプリケーション
├── requirements.txt       # Python依存関係
├── static/
│   ├── css/
│   │   └── style.css      # カスタムスタイル
│   └── js/
│       └── main.js        # JavaScript
├── templates/
│   ├── base.html          # ベーステンプレート
│   ├── index.html         # ホームページ
│   ├── products.html      # 商品ページ
│   ├── classes.html       # 料理教室ページ
│   └── contact.html       # お問い合わせページ
└── README.md
```

## 🎨 デザインコンセプト

- 温かみのある色調（オレンジ、ブラウン系）
- 料理・食品関連のイメージ
- シンプルで使いやすいUI
- モバイル対応

## 📞 お問い合わせ

ご質問やご要望はGitHub Issuesまでお願いします。