# study-log-cli

Pythonで作る学習記録CLIアプリです。学習記録の追加、削除、一覧表示、科目別一覧表示ができ、CSV / JSON / TXT 形式でファイル出力できます。

この作品では、継承を使っています。親クラス `ReportExporter` に共通情報を持たせ、子クラス `CsvExporter`、`JsonExporter`、`TextExporter` で `export()` の中身を変える構成です。

## 機能

- 学習記録の追加
- 学習記録の削除
- 過去の学習記録の一覧表示
- 特定の科目のみの一覧表示
- CSV / JSON / TXT 形式でのファイル出力

## クラス構成

- `StudyRecord` : 学習記録1件を表すデータクラス。
- `StudyLogManager` : 記録の追加、削除、一覧取得、科目絞り込みを担当するクラス。
- `ReportExporter` : 出力処理の親クラス。`operation_time` と `operation_description` を共通フィールドとして持つクラス。
- `CsvExporter` / `JsonExporter` / `TextExporter` : 出力形式ごとの差分を担当する子クラス。

## 継承の考え方

このアプリでは、共通点と差分を分けて設計しました。共通点は「操作日時」「操作内容」であり、差分は「CSV / JSON / TXT での出力方法」です。

親クラスでは共通情報と共通メソッドを持たせ、子クラスでは `export()` を上書きしています。親クラスで未実装のメソッドに `NotImplementedError` を入れることで、子クラスで実装すべきことを明示しています。

## ファイル構成

```text
study-log-cli/
├── main.py
├── README.md
└── docs/
    ├── prompt.md
    ├── policy.md
    ├── understanding the content of the code.md
    
```



このリポジトリでは、完成コードだけでなく、設計で迷った点や間違った点、学んだこと、修正した理解も `docs/` に残します。