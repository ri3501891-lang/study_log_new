import csv
from dataclasses import asdict, dataclass
from datetime import datetime
import json
import os  # 環境変数を扱うために追加

from dotenv import load_dotenv  # .envファイルを読み込むために追加
import requests  # Slackにデータを送信するために追加

# アプリ起動時に.envファイルを読み込む
load_dotenv()


@dataclass
class StudyRecord:
    id: int
    date: str
    subject: str
    minutes: int


# =====================================================================
# 新しく追加：Slackへ通知を送るための専用クラス
# =====================================================================
class SlackNotifier:

    def __init__(self):
        # .envファイルから「SLACK_WEBHOOK_URL」を取得する
        self.webhook_url = os.getenv("SLACK_WEBHOOK_URL")

    def notify_study(self, record: StudyRecord):
        # URLが設定されていない場合は処理をスキップする（エラー落ちを防ぐ安全策）
        if not self.webhook_url:
            print(
                "[Warning] SlackのWebhook URLが設定されていないため、通知をスキップしました。"
            )
            return

        # Slackに送るメッセージの見た目を整える
        message = (
            f"🚀 *【学習記録が追加されました！】*\n"
            f"━━━━━━━━━━━━━━━━━━━━━\n"
            f"📅 *日付:* {record.date}\n"
            f"📚 *科目:* {record.subject}\n"
            f"⏱️ *時間:* {record.minutes} 分\n"
            f"━━━━━━━━━━━━━━━━━━━━━\n"
            f"🔥 _継続は力なり！この調子で頑張りましょう！_"
        )

        # Slackが指定しているデータ形式（JSON）に変換する
        payload = {"text": message}

        try:
            # 実際にSlackのURLに向けてデータを送信する（API通信）
            response = requests.post(self.webhook_url, json=payload)

            # ステータスコードが200（成功）以外ならエラーを発生させる
            if response.status_code == 200:
                print("Slackに学習記録を通知しました！")
            else:
                print(f"Slack通知に失敗しました: Status {response.status_code}")
        except Exception as e:
            print(f"通信エラーが発生しました: {e}")


# =====================================================================


class StudyLogManager:

    def __init__(self):
        self.records = []
        self.next_id = 1
        # 管理クラスの中で、Slack通知クラスを使えるようにインスタンス化しておく
        self.notifier = SlackNotifier()

    def add_record(self, date, subject, minutes):
        record = StudyRecord(self.next_id, date, subject, minutes)
        self.records.append(record)
        self.next_id += 1
        print(f"記録を追加しました: {record}")

        # ★ 記録が正常に追加されたら、自動でSlackに通知を飛ばす
        self.notifier.notify_study(record)

    def delete_record(self, record_id):
        for record in self.records:
            if record.id == record_id:
                self.records.remove(record)
                print(f"記録を削除しました: id={record_id}")
                return
        print(f"id={record_id} の記録は見つかりませんでした。")

    def list_records(self):
        return self.records

    def filter_by_subject(self, subject):
        return [record for record in self.records if record.subject == subject]

    def display_records(self, records):
        if not records:
            print("表示する記録がありません。")
            return

        print("---- 学習記録一覧 ----")
        for record in records:
            print(
                f"id={record.id}, date={record.date}, "
                f"subject={record.subject}, minutes={record.minutes}"
            )


class ReportExporter:

    def __init__(self, operation_description):
        self.operation_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.operation_description = operation_description

    def show_export_info(self):
        print(f"操作日時: {self.operation_time}")
        print(f"操作内容: {self.operation_description}")

    def export(self, records, filename):
        raise NotImplementedError("子クラスで export() を実装してください。")


class CsvExporter(ReportExporter):

    def __init__(self, operation_description):
        super().__init__(operation_description)

    def export(self, records, filename):
        with open(filename, "w", newline="", encoding="utf-8") as file:
            fieldnames = ["id", "date", "subject", "minutes"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            for record in records:
                writer.writerow(asdict(record))

        self.show_export_info()
        print(f"CSVファイルに出力しました: {filename}")


class JsonExporter(ReportExporter):

    def __init__(self, operation_description):
        super().__init__(operation_description)

    def export(self, records, filename):
        data = [asdict(record) for record in records]
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

        self.show_export_info()
        print(f"JSONファイルに出力しました: {filename}")


class TextExporter(ReportExporter):

    def __init__(self, operation_description):
        super().__init__(operation_description)

    def export(self, records, filename):
        with open(filename, "w", encoding="utf-8") as file:
            file.write("学習記録一覧\n")
            file.write("====================\n")
            for record in records:
                file.write(
                    f"id={record.id}, date={record.date}, "
                    f"subject={record.subject}, minutes={record.minutes}\n"
                )

        self.show_export_info()
        print(f"TXTファイルに出力しました: {filename}")


def main():
    manager = StudyLogManager()

    # ここで「記録を追加」したタイミングで、裏で自動的にSlack通知が走ります
    manager.add_record("2026-05-27", "Python", 90)
    manager.add_record("2026-05-27", "SQL", 60)
    manager.add_record("2026-05-28", "Python", 45)

    print()
    all_records = manager.list_records()
    manager.display_records(all_records)

    print()
    python_records = manager.filter_by_subject("Python")
    print("---- Python の記録のみ ----")
    manager.display_records(python_records)

    print()
    manager.delete_record(2)

    print()
    updated_records = manager.list_records()
    print("---- 削除後の一覧 ----")
    manager.display_records(updated_records)

    print()
    csv_exporter = CsvExporter("全学習記録をCSV形式で出力")
    csv_exporter.export(updated_records, "study_records.csv")

    print()
    json_exporter = JsonExporter("Python科目の記録をJSON形式で出力")
    json_exporter.export(python_records, "python_records.json")

    print()
    text_exporter = TextExporter("全学習記録をTXT形式で出力")
    text_exporter.export(updated_records, "study_records.txt")


if __name__ == "__main__":
    main()