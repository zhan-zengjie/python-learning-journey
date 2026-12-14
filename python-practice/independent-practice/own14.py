from abc import ABC, abstractmethod
import json


class Record:
    def __init__(self, date, product, quantity, price, region):
        self.date = date
        self.product = product
        self.quantity = int(quantity)
        self.price = int(price)
        self.region = region

    def amount(self):
        return self.quantity * self.price


class FileReader(ABC):
    def __init__(self, path):
        self.path = path

    @abstractmethod
    def read_data(self):
        pass


class TextFileReader(FileReader):
    def read_data(self):
        with open(self.path, "r", encoding="utf-8") as f:
            f.readline()
            records = []
            for num, line in enumerate(f, start=2):
                parts = line.strip().split(",")
                count = len(parts)
                if count != 5:
                    print(f"第{num}行有{count}列（应为5列）")
                    continue
                records.append(Record(parts[0], parts[1], parts[2], parts[3], parts[4]))
            return records


class JsonFileReader(FileReader):
    def read_data(self):
        with open(self.path, "r", encoding="utf-8") as f:
            item = json.load(f)
            records = []
            for result in item:
                records.append(
                    Record(
                        result["date"],
                        result["product"],
                        result["quantity"],
                        result["price"],
                        result["region"],
                    )
                )
        return records


if __name__ == "__main__":
    csv_reader = TextFileReader(r"D:\code_work\python-basics\sales_data.csv")
    csv_records = csv_reader.read_data()
    print(len(csv_records))
    print(sum(r.amount() for r in csv_records))
    json_reader = JsonFileReader(r"D:\code_work\python-basics\sales_data.json")
    json_records = json_reader.read_data()
    print(len(json_records))
    print(sum(r.amount() for r in json_records))
