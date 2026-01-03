import os
from dotenv import load_dotenv

load_dotenv()  # .envファイルを読み込み

import hmac
import hashlib
import base64
import secrets
from urllib.parse import urlencode, quote

from flask import Flask, Response, jsonify, request

app = Flask(__name__)

# =============================================================================
# 環境変数から設定を読み込み
# =============================================================================

# --- Required Parameters (必須) ---
# Organization slug: "blobsrus" -> https://blobsrus.embed-omniapp.co/embed/login
ORG_SLUG = os.environ.get("OMNI_EMBED_ORG_SLUG", "")
EMBED_SECRET = os.environ.get("OMNI_EMBED_SECRET", "")
# Content path: /dashboards/<content_id> or /w/<content_id>
CONTENT_PATH = os.environ.get("OMNI_CONTENT_PATH", "")
# External user ID
EXTERNAL_ID = os.environ.get("OMNI_EXTERNAL_ID", "")
# User display name
USER_NAME = os.environ.get("OMNI_USER_NAME", "")

# --- Optional Parameters (任意) ---
# アルファベット順（署名生成時の順序に従う）
ACCESS_BOOST = os.environ.get("OMNI_ACCESS_BOOST")
CONNECTION_ROLES = os.environ.get("OMNI_CONNECTION_ROLES")  # JSON string
CUSTOM_THEME = os.environ.get("OMNI_CUSTOM_THEME")  # JSON string
CUSTOM_THEME_ID = os.environ.get("OMNI_CUSTOM_THEME_ID")
EMAIL = os.environ.get("OMNI_EMAIL")
ENTITY = os.environ.get("OMNI_ENTITY")
ENTITY_FOLDER_CONTENT_ROLE = os.environ.get("OMNI_ENTITY_FOLDER_CONTENT_ROLE")
FILTER_SEARCH_PARAM = os.environ.get("OMNI_FILTER_SEARCH_PARAM")  # URI encoded
GROUPS = os.environ.get("OMNI_GROUPS")
LINK_ACCESS = os.environ.get("OMNI_LINK_ACCESS")
MODE = os.environ.get("OMNI_MODE")
PREFERS_DARK = os.environ.get("OMNI_PREFERS_DARK")
THEME = os.environ.get("OMNI_THEME")
USER_ATTRIBUTES = os.environ.get("OMNI_USER_ATTRIBUTES")  # JSON string
ENTITY_FOLDER_GROUP_CONTENT_ROLE = os.environ.get("OMNI_ENTITY_FOLDER_GROUP_CONTENT_ROLE")
UI_SETTINGS = os.environ.get("OMNI_UI_SETTINGS")  # JSON string

# Server port
PORT = int(os.environ.get("PORT", "8000"))


def base64url_no_padding(raw: bytes) -> str:
    """Node の base64url と同様に、URL-safe Base64でパディング '=' を除去"""
    return base64.urlsafe_b64encode(raw).decode("utf-8").rstrip("=")


def sign_standard_sso(login_url: str, secret: str, params: dict) -> str:
    """
    Omni Standard SSO の manual generation 手順に合わせて署名する。
    https://docs.omni.co/embed/setup/standard-sso
    
    必須: contentPath, externalId, name, nonce
    連結順:
      login URL
      contentPath
      externalId
      name
      nonce
    任意: ドキュメント記載順（アルファベット順）で存在するものだけ追加
    """
    required_order = ["contentPath", "externalId", "name", "nonce"]

    # ドキュメント記載の optional properties（この順序で追加）
    optional_order = [
        "accessBoost",
        "connectionRoles",
        "customTheme",
        "customThemeId",
        "email",
        "entity",
        "entityFolderContentRole",
        "filterSearchParam",
        "groups",
        "linkAccess",
        "mode",
        "prefersDark",
        "theme",
        "userAttributes",
        "entityFolderGroupContentRole",
        "uiSettings",
    ]

    parts = [login_url]
    for k in required_order:
        if k not in params or params[k] is None:
            raise ValueError(f"Missing required param: {k}")
        parts.append(str(params[k]))

    for k in optional_order:
        if k in params and params[k] is not None:
            parts.append(str(params[k]))

    data = "\n".join(parts)

    digest = hmac.new(
        secret.encode("utf-8"),
        data.encode("utf-8"),
        hashlib.sha256
    ).digest()

    return base64url_no_padding(digest)


def get_optional_params() -> dict:
    """環境変数からオプションパラメータを取得してdictで返す"""
    params = {}
    
    if ACCESS_BOOST:
        params["accessBoost"] = ACCESS_BOOST
    if CONNECTION_ROLES:
        params["connectionRoles"] = CONNECTION_ROLES
    if CUSTOM_THEME:
        params["customTheme"] = CUSTOM_THEME
    if CUSTOM_THEME_ID:
        params["customThemeId"] = CUSTOM_THEME_ID
    if EMAIL:
        params["email"] = EMAIL
    if ENTITY:
        params["entity"] = ENTITY
    if ENTITY_FOLDER_CONTENT_ROLE:
        params["entityFolderContentRole"] = ENTITY_FOLDER_CONTENT_ROLE
    if FILTER_SEARCH_PARAM:
        params["filterSearchParam"] = FILTER_SEARCH_PARAM
    if GROUPS:
        params["groups"] = GROUPS
    if LINK_ACCESS:
        params["linkAccess"] = LINK_ACCESS
    if MODE:
        params["mode"] = MODE
    if PREFERS_DARK:
        params["prefersDark"] = PREFERS_DARK.lower()
    if THEME:
        params["theme"] = THEME
    if USER_ATTRIBUTES:
        params["userAttributes"] = USER_ATTRIBUTES
    if ENTITY_FOLDER_GROUP_CONTENT_ROLE:
        params["entityFolderGroupContentRole"] = ENTITY_FOLDER_GROUP_CONTENT_ROLE
    if UI_SETTINGS:
        params["uiSettings"] = UI_SETTINGS
    
    return params


def build_embed_login_url(
    content_path: str | None = None,
    external_id: str | None = None,
    name: str | None = None,
    **override_params
) -> str:
    """
    Omni Embed の署名付きログインURLを生成する。
    
    引数で指定されたパラメータは環境変数の値を上書きする。
    """
    # 必須パラメータ（引数 > 環境変数）
    final_content_path = content_path or CONTENT_PATH
    final_external_id = external_id or EXTERNAL_ID
    final_name = name or USER_NAME
    
    if not ORG_SLUG:
        raise ValueError("OMNI_EMBED_ORG_SLUG is required")
    if not EMBED_SECRET:
        raise ValueError("OMNI_EMBED_SECRET is required")
    if not final_content_path:
        raise ValueError("OMNI_CONTENT_PATH is required")
    if not final_external_id:
        raise ValueError("OMNI_EXTERNAL_ID is required")
    if not final_name:
        raise ValueError("OMNI_USER_NAME is required")
    
    login_url = f"https://{ORG_SLUG}.embed-omniapp.co/embed/login"

    # nonce は「ユニークな32文字」の想定なので hex(16bytes)=32 chars を使う
    nonce = secrets.token_hex(16)

    # 必須パラメータ
    params = {
        "contentPath": final_content_path,
        "externalId": final_external_id,
        "name": final_name,
        "nonce": nonce,
    }
    
    # オプションパラメータ（環境変数から）
    params.update(get_optional_params())
    
    # 引数で上書き
    for key, value in override_params.items():
        if value is not None:
            if key == "prefersDark" and isinstance(value, bool):
                params[key] = str(value).lower()
            else:
                params[key] = value

    signature = sign_standard_sso(login_url, EMBED_SECRET, params)

    # URLのクエリとしては signature を付与して完成
    query = {k: v for k, v in params.items() if v is not None}
    query["signature"] = signature

    return login_url + "?" + urlencode(query, quote_via=quote)


@app.get("/embed-url")
def embed_url_json():
    """署名付きEmbed URLをJSONで返すAPIエンドポイント"""
    # クエリパラメータで上書き可能
    override = {}
    
    if request.args.get("contentPath"):
        override["contentPath"] = request.args.get("contentPath")
    if request.args.get("externalId"):
        override["externalId"] = request.args.get("externalId")
    if request.args.get("name"):
        override["name"] = request.args.get("name")
    if request.args.get("theme"):
        override["theme"] = request.args.get("theme")
    if request.args.get("prefersDark"):
        override["prefersDark"] = request.args.get("prefersDark").lower() == "true"
    if request.args.get("entity"):
        override["entity"] = request.args.get("entity")
    if request.args.get("email"):
        override["email"] = request.args.get("email")

    try:
        url = build_embed_login_url(**override)
        return jsonify({"embedUrl": url})
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


@app.get("/")
def index():
    """iframe でダッシュボードを表示するデモページ"""
    try:
        url = build_embed_login_url()
    except ValueError as e:
        return Response(
            f"<h1>Configuration Error</h1><p>{e}</p><p>Please check your .env file.</p>",
            status=500,
            mimetype="text/html"
        )

    html = f"""<!doctype html>
<html>
  <head>
    <meta charset="utf-8" />
    <title>Omni Embed Standard SSO - Minimal Demo</title>
    <style>
      html, body {{ height: 100%; margin: 0; }}
      .wrap {{ height: 100%; display: flex; flex-direction: column; }}
      .bar {{ padding: 8px 12px; font-family: sans-serif; border-bottom: 1px solid #ddd; }}
      iframe {{ flex: 1; border: 0; width: 100%; }}
      code {{ font-size: 12px; word-break: break-all; }}
    </style>
  </head>
  <body>
    <div class="wrap">
      <div class="bar">
        <div>Embed URL (debug): <code>{url}</code></div>
      </div>
      <iframe src="{url}" allow="clipboard-read; clipboard-write"></iframe>
    </div>
  </body>
</html>
"""
    return Response(html, mimetype="text/html")


if __name__ == "__main__":
    # ローカル起動
    app.run(host="0.0.0.0", port=PORT, debug=True)
