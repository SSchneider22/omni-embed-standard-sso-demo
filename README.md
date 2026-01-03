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

## セットアップ

詳細なセットアップ手順は後述します。
