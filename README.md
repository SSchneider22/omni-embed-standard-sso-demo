# Omni Embed Standard SSO Demo

最小構成の Flask アプリで Omni Embed（Standard SSO）の署名付き URL 生成を検証するデモプロジェクトです。

## 概要

このプロジェクトは以下を実現します：
- サーバーサイドで HMAC-SHA256 署名を生成
- Omni の Standard SSO 仕様に準拠した embed URL を生成
- Flask で API エンドポイントと iframe デバッグページを提供

## 必須要件

- Python 3.12+
- [uv](https://github.com/astral-sh/uv) パッケージマネージャー
- Omni 組織の Embed Secret（Settings > Embed > Admin で生成）

## クイックスタート

```bash
# 1. 依存関係のインストール
uv sync

# 2. 環境変数の設定
cp .env.example .env
# .env を編集して OMNI_EMBED_ORG_SLUG と OMNI_EMBED_SECRET を設定

# 3. アプリの起動
uv run python app.py
```

ブラウザで http://localhost:8000/ を開くとデモページが表示されます。

## ドキュメント

- [セットアップ手順](./docs/setup.md) - 詳細なセットアップ方法
- [使い方](./docs/usage.md) - エンドポイントとパラメータの説明

## エンドポイント

| パス | 説明 |
|------|------|
| `GET /` | iframe でダッシュボードを表示するデモページ |
| `GET /embed-url` | 署名付き Embed URL を JSON で返す API |

## ライセンス

MIT
