
# study-log-cli

Pythonで作る学習記録CLIアプリです。学習記録の追加、削除、一覧表示、科目別一覧表示ができ、CSV / JSON / TXT 形式でファイル出力できます。さらに、新機能として学習記録の追加時にリアルタイムでSlackへ通知する機能を搭載しています。

この作品では、継承を使っています。親クラス `ReportExporter` に共通情報を持たせ、子クラス `CsvExporter`、`JsonExporter`、`TextExporter` で `export()` の中身を変える構成です。

## 機能

- 学習記録の追加（★同時にSlackの指定チャンネルへ自動通知）
- 学習記録の削除
- 過去の学習記録の一覧表示
- 特定の科目のみの一覧表示
- CSV / JSON / TXT 形式でのファイル出力

## クラス構成

- `StudyRecord` : 学習記録1件を表すデータクラス。
- `StudyLogManager` : 記録の追加、削除、一覧取得、科目絞り込みを担当するクラス。
- `SlackNotifier` : ★新設。環境変数からWebhook URLを安全に読み込み、Slack APIへの通知処理とエラーハンドリングを担当するクラス。
- `ReportExporter` : 出力処理の親クラス。`operation_time` と `operation_description` を共通フィールドとして持つクラス。
- `CsvExporter` / `JsonExporter` / `TextExporter` : 出力形式ごとの差分を担当する子クラス。

## 継承の考え方

このアプリでは、共通点と差分を分けて設計しました。共通点は「操作日時」「操作内容」であり、差分は「CSV / JSON / TXT での出力方法」です。

親クラスでは共通情報と共通メソッドを持たせ、子クラスでは `export()` を上書きしています。親クラスで未実装のメソッドに `NotImplementedError` を入れることで、子クラスで実装すべきことを明示しています。

## 💡 こだわりポイント（実務を意識した設計）

- **単一責任の原則（カプセル化）:**
  通知ロジックを管理クラスに直接記述せず、独立した `SlackNotifier` クラスに分離させることで、プログラムの保守性を高めています。
- **セキュリティ対策（環境変数の活用）:**
  SlackのWebhook URLのような機密情報はソースコード内に直接書き込まず、`.env` ファイルに切り出して `os` ライブラリ経由で読み込む構成にしています。また、`.env` を `.gitignore` に登録することで、GitHubへの機密情報流出を防止しています。
- **堅牢なエラーハンドリング:**
  ネットワークの切断やAPI側のトラブルを想定し、通信処理を `try-except` で囲んでいます。万が一送信に失敗しても、メインの学習記録システムが巻き添えでクラッシュしない設計を施しています。

## ファイル構成

```text
study-log-cli/
├── main.py
├── .env                 # ★新設：SlackのWebhook URLを管理（GitHub非公開）
├── .gitignore           # ★新設：.envをGitHubの公開対象から外す設定
├── README.md            #
└── docs/                #
    ├── prompt.md        #
    ├── policy.md        #
    └── understanding the content of the code.md  #


このリポジトリでは、完成コードだけでなく、設計で迷った点や間違った点、学んだこと、修正した理解も `docs/` に残します。