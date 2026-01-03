# 使い方

このドキュメントでは、Omni Embed Standard SSO Demo の使い方を説明します。

## アプリケーションの起動

```bash
uv run python app.py
```

サーバーが起動すると、以下のメッセージが表示されます：

```
 * Running on http://0.0.0.0:8000
 * Debug mode: on
```

## エンドポイント

### `GET /` - デモページ

ブラウザで http://localhost:8000/ を開くと、Omni のダッシュボードが iframe で表示されます。

- 生成された Embed URL がデバッグ表示される
- iframe 内に実際の Omni コンテンツが表示される

### `GET /embed-url` - Embed URL 取得 API

署名付き Embed URL を JSON 形式で取得できます：

```bash
curl http://localhost:8000/embed-url
```

レスポンス例：
```json
{
  "embedUrl": "https://your-org.embed-omniapp.co/embed/login?contentPath=..."
}
```

#### クエリパラメータで上書き

以下のパラメータはクエリで上書き可能です：

| パラメータ | 説明 |
|-----------|------|
| `contentPath` | 埋め込むコンテンツのパス |
| `externalId` | 外部ユーザー ID |
| `name` | ユーザー表示名 |
| `theme` | テーマ名 |
| `prefersDark` | ダークモード（`true`/`false`） |
| `entity` | エンティティ名 |
| `email` | ユーザーメールアドレス |

使用例：

```bash
# カスタムコンテンツパスを指定
curl "http://localhost:8000/embed-url?contentPath=/dashboards/12345678"

# テーマとダークモードを指定
curl "http://localhost:8000/embed-url?theme=vibes&prefersDark=true"
```

## トラブルシューティング

### Configuration Error

アプリ起動時にエラーが発生する場合：

1. `.env` ファイルが存在することを確認
2. 必須パラメータがすべて設定されていることを確認：
   - `OMNI_EMBED_ORG_SLUG`
   - `OMNI_EMBED_SECRET`
   - `OMNI_CONTENT_PATH`
   - `OMNI_EXTERNAL_ID`
   - `OMNI_USER_NAME`
3. 値の前後に余分な空白やクォートがないことを確認

### iframe に何も表示されない

1. `OMNI_EMBED_ORG_SLUG` が正しいか確認
2. `OMNI_CONTENT_PATH` が有効なコンテンツを指しているか確認
3. Omni の Embed 設定でドメインが許可されているか確認
