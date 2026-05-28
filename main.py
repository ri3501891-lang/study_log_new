import csv
import json
from dataclasses import dataclass, asdict
from datetime import datetime


@dataclass
class StudyRecord:
    id: int
    date: str
    subject: str
    minutes: int


class StudyLogManager:
    def __init__(self):
        self.records = []
        self.next_id = 1

    def add_record(self, date, subject, minutes):
        record = StudyRecord(self.next_id, date, subject, minutes)
        self.records.append(record)
        self.next_id += 1
        print(f"記録を追加しました: {record}")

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

    