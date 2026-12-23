from abc import ABC, abstractmethod
import typing
from typing import Any, Protocol


class DataProcessor(ABC):
    _name = "Data Processor"

    def __init__(self) -> None:
        self._data: list[str] = []
        self._rank: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        result: tuple[int, str] = (self._rank, self._data.pop(0))
        self._rank += 1
        return result

    def has_output(self) -> bool:
        if len(self._data) > 0:
            return True
        return False

    def __str__(self) -> str:
        total: int = self._rank + len(self._data)
        return (f"{self._name}: total {total} items processed, remaining "
                f"{len(self._data)} on processor")


class NumericProcessor(DataProcessor):
    _name: str = "Numeric Processor"

    def validate(self, data: Any) -> bool:
        if isinstance(data, int | float):
            return True
        elif isinstance(data, list):
            for item in data:
                if not isinstance(item, int | float):
                    return False
            return True
        return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        if isinstance(data, list):
            for obj in data:
                self._data.append(str(obj))
        else:
            self._data.append(str(data))


class TextProcessor(DataProcessor):
    _name: str = "Text Processor"

    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True
        elif isinstance(data, list):
            for item in data:
                if not isinstance(item, str):
                    return False
            return True
        return False

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")
        if isinstance(data, list):
            for obj in data:
                self._data.append(obj)
        else:
            self._data.append(data)


class LogProcessor(DataProcessor):
    _name: str = "Log Processor"

    def _validate_logs(self, data: Any) -> bool:
        if not isinstance(data, dict):
            return False

        if "log_level" not in data:
            return False

        if "log_message" not in data:
            return False

        for key, value in data.items():
            if not isinstance(key, str):
                return False
            if not isinstance(value, str):
                return False

        return True

    def validate(self, data: Any) -> bool:
        if self._validate_logs(data):
            return True
        elif isinstance(data, list):
            for item in data:
                if not self._validate_logs(item):
                    return False
            return True
        return False

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")
        if isinstance(data, list):
            for obj in data:
                self._data.append(obj["log_level"] + ": "
                                  + obj["log_message"])
        else:
            self._data.append(data["log_level"] + ": "
                              + data["log_message"])


class ExportPlugin(Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        ...


class CSVPlugin():
    def process_output(self, data: list[tuple[int, str]]) -> None:
        csv: str = ""

        for index in range(len(data)):
            if "," in data[index][1]:
                csv += "\"" + data[index][1] + "\""
            else:
                csv += data[index][1]

            if index != len(data) - 1:
                csv += ","

        print("CSV Output:")
        print(csv)


class JSONPlugin():
    def process_output(self, data: list[tuple[int, str]]) -> None:
        json: str = "{"

        for index in range(len(data)):
            json += "\""
            json += "item_" + str(data[index][0])
            json += "\""
            json += ": "
            json += "\"" + data[index][1]
            json += "\""

            if index != len(data) - 1:
                json += ", "

        json += "}"

        print("JSON Output:")
        print(json)


class DataStream:
    def __init__(self) -> None:
        self._processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self._processors.append(proc)

    def process_stream(self, stream: list[typing.Any]) -> None:
        processed: bool = False
        for strea in stream:
            processed = False
            for pro in self._processors:
                if pro.validate(strea):
                    pro.ingest(strea)
                    processed = True
                    break
            if not processed:
                print("DataStream error - Can't process element in stream:"
                      f" {strea}")

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        for pro in self._processors:
            print(pro)
        if len(self._processors) == 0:
            print("No processor found, no data")

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        for proc in self._processors:
            tuples: list[tuple[int, str]] = []

            for _ in range(nb):
                if not proc.has_output():
                    break
                tuples.append(proc.output())

            plugin.process_output(tuples)


if __name__ == "__main__":
    print("=== Code Nexus - Data Pipeline ===")

    stream = DataStream()

    print("\nInitialize Data Stream...")
    stream.print_processors_stats()

    print("\nRegistering Processors")

    stream.register_processor(NumericProcessor())
    stream.register_processor(TextProcessor())
    stream.register_processor(LogProcessor())

    batch1: list[Any] = ["Hello world", [3.14, -1, 2.71], [
        {"log_level": "WARNING", "log_message": "Telnet access! Use"
         "ssh instead"}, {"log_level": "INFO", "log_message": "User wil is"
                          "connected"}], 42, ["Hi", "five"]]

    print(f"\nSend first batch of data: {batch1}")
    stream.process_stream(batch1)
    print("")
    stream.print_processors_stats()

    print("\nSend 3 processed data from each processor "
          "to a CSV plugin:")

    stream.output_pipeline(3, CSVPlugin())
    print("")
    stream.print_processors_stats()

    batch2: list[Any] = [
        21,
        ["I love AI", "LLMs are wonderful", "Stay healthy"],
        [
            {
                "log_level": "ERROR",
                "log_message": "500 server crash"
            },
            {
                "log_level": "NOTICE",
                "log_message": "Certificate expires in 10 days"
            }
        ],
        [32, 42, 64, 84, 128, 168],
        "World hello"
    ]

    print(f"\nSend another batch of data: {batch2}")
    stream.process_stream(batch2)
    print("")
    stream.print_processors_stats()

    print("\nSend 5 processed data from each processor "
          "to a JSON plugin:")

    stream.output_pipeline(5, JSONPlugin())
    print("")
    stream.print_processors_stats()
