# セットアップ手順

このドキュメントでは、Omni Embed Standard SSO Demo のセットアップ方法を説明します。

## 前提条件

- **Python 3.12 以上**
- **[uv](https://github.com/astral-sh/uv)** パッケージマネージャー
- **Omni 組織のアカウント** と **Embed Secret**

## 1. リポジトリのクローン

```bash
git clone <repository-url>
cd omni-embed-standard-sso-demo
```

## 2. 依存関係のインストール

```bash
uv sync
```

## 3. 環境変数の設定

`.env.example` をコピーして `.env` ファイルを作成します：

```bash
cp .env.example .env
```

### 必須パラメータ

`.env` ファイルで以下の値を設定してください：

| 変数名 | 説明 | 例 |
|--------|------|-----|
| `OMNI_EMBED_ORG_SLUG` | 組織スラッグ | `blobsrus` |
| `OMNI_EMBED_SECRET` | Embed Secret | Settings > Embed > Admin で取得 |
| `OMNI_CONTENT_PATH` | 埋め込むコンテンツのパス | `/dashboards/12345678` |
| `OMNI_EXTERNAL_ID` | 外部ユーザーID | `user-001` |
| `OMNI_USER_NAME` | ユーザー表示名 | `Demo User` |

### オプションパラメータ

必要に応じて以下のパラメータも設定できます（署名生成順）：

| 変数名 | 説明 |
|--------|------|
| `OMNI_ACCESS_BOOST` | アクセスブースト設定 |
| `OMNI_CONNECTION_ROLES` | 接続ロール（JSON文字列） |
| `OMNI_CUSTOM_THEME` | カスタムテーマ（JSON文字列） |
| `OMNI_CUSTOM_THEME_ID` | カスタムテーマID |
| `OMNI_EMAIL` | ユーザーメールアドレス |
| `OMNI_ENTITY` | エンティティ名（マルチテナント用） |
| `OMNI_ENTITY_FOLDER_CONTENT_ROLE` | エンティティフォルダコンテンツロール |
| `OMNI_FILTER_SEARCH_PARAM` | フィルタ検索パラメータ（URIエンコード済み） |
| `OMNI_GROUPS` | グループ |
| `OMNI_LINK_ACCESS` | リンクアクセス設定 |
| `OMNI_MODE` | モード |
| `OMNI_PREFERS_DARK` | ダークモード（`true`/`false`） |
| `OMNI_THEME` | テーマ名（例: `vibes`） |
| `OMNI_USER_ATTRIBUTES` | ユーザー属性（JSON文字列） |
| `OMNI_ENTITY_FOLDER_GROUP_CONTENT_ROLE` | エンティティフォルダグループコンテンツロール |
| `OMNI_UI_SETTINGS` | UI設定（JSON文字列） |

### Embed Secret の取得方法

1. Omni にログイン
2. **Settings** > **Embed** > **Admin** に移動
3. 「Generate Secret」をクリック
4. 表示される Secret をコピーして `.env` に貼り付け

> ⚠️ **注意**: Embed Secret は機密情報です。絶対に Git にコミットしないでください。

## 4. セットアップ完了

これでセットアップは完了です。[使い方](./usage.md) を参照してアプリケーションを起動してください。
