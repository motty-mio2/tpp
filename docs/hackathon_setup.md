# ハッカソン用：Gmail×Gemini×MCP（Notion管理）プロトタイプ手順

## 概要
- Gmail APIでメールを取得
- Geminiで内容を要約・分類
- MCP（Model Context Protocol）＋カスタムインストラクションでNotion DBを管理

---

## 1. プロジェクト初期化
- `uv init --lib` でPythonプロジェクト作成

## 2. 必要パッケージのインストール
- Gmail API用: `google-auth`, `google-auth-oauthlib`, `google-api-python-client`
- Gemini用: `google-generativeai`（またはOpenAI互換API）
- MCP用: MCPクライアントSDK（例: `pip install mcp-sdk` など、利用環境に応じて）
- その他: `requests`, `python-dotenv`

例：
```zsh
uv pip install google-auth google-auth-oauthlib google-api-python-client google-generativeai requests python-dotenv
```

---

## 3. APIキー・認証情報の準備
- Gmail: Google CloudでOAuth認証情報（credentials.json）取得
- Gemini: Google AI StudioでAPIキー取得
- MCP: 利用環境に応じてAPIキーやエンドポイント設定

`.env`例：
```
GMAIL_CREDENTIALS=credentials.json
GEMINI_API_KEY=xxx
MCP_API_KEY=xxx
```

---

## 4. ディレクトリ・ファイル構成例
```
tpp/
  main.py
  gmail_client.py
  gemini_client.py
  notion_mcp_client.py
  .env
  pyproject.toml
  README.md
```

---

## 5. 実装フロー
1. `gmail_client.py`：Gmail APIでメール取得
2. `gemini_client.py`：Geminiで要約・分類（新規/返信など）
3. `notion_mcp_client.py`：MCP＋カスタムインストラクションでNotion DBに登録・整理
4. `main.py`：上記を連携し、一連の自動化フローを実装

---

## 6. MCPカスタムインストラクション例
- 新規メール：
  - 「この内容をNotionのDBに新規タスクとして追加してください。タグは'新規'、要約も記載してください。」
- 返信メール：
  - 「この内容は既存タスクへの返信です。該当タスクに'返信'タグを追加し、コメント欄に内容を追記してください。」

---

## 7. 最小MVP例
- CLIで `python main.py` 実行 → Gmailから最新メール取得 → Geminiで要約・分類 → MCP経由でNotionに登録
- ログで「新規/返信」「要約」「Notion登録完了」などを表示

---

## 8. 補足
- 2時間で動くプロトタイプを目指す場合、UIは不要。CLIまたはログ出力で十分。
- APIキーや認証情報の管理は `.env` で行う。
- MCPやGeminiのAPI仕様は公式ドキュメント参照。

---

何か詰まったら、各APIの公式サンプルやCopilot/Geminiのコード生成を活用してください。