## 今回分からなかった main.py のコードの整理

## １． @dataclass と asdict

from dataclasses import dataclass, asdict

@dataclass
class StudyRecord:
    id: int
    date: str
    subject: str
    minutes: int

@dataclass
データを入れるだけのクラス用の「自動生成ツール」。
__init__() や __repr__() を自動で作ってくれるので、フィールドだけ書けばよくなる。

asdict(record)
dataclass のインスタンスを 辞書（dict）に変換する関数。
こうしておくと、CSV や JSON に書き出すときに使いやすい


##  2. __init__(self)（コンストラクタ）

class StudyLogManager:
    def __init__(self):
        self.records = []
        self.next_id = 1

インスタンスを作った瞬間に 自動で1回だけ呼ばれるメソッド。

この中で self.records や self.next_id をセットして、
「このクラスのオブジェクトは最初こういう状態でスタートする」と決めている。


## 3.  list_records(self)

def list_records(self):
    return self.records

self.records（現在の学習記録が全部入ったリスト）を そのまま返すだけのメソッド。

役割は「今持っている記録一覧を外から取り出すための入口」。


##  4. raise NotImplementedError(...)

class ReportExporter:
    def export(self, records, filename):
        raise NotImplementedError("子クラスで export() を実装してください。")

親クラス側では中身を実装せず、「ここは子クラスで必ず上書きしてね」 と伝えるための書き方。

子クラスで export() を実装しないまま呼ぶと NotImplementedError が出て、
「実装を忘れている」ことにすぐ気づける。

