from abc import ABC, abstractmethod
import typing
from typing import Any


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


if __name__ == "__main__":
    print("=== Code Nexus - Data Stream ===")

    stream: DataStream = DataStream()
    numeric_processor: DataProcessor = NumericProcessor()
    text_processor: DataProcessor = TextProcessor()
    log_processor: DataProcessor = LogProcessor()

    print("\nInitialize Data Stream...")
    stream.print_processors_stats()

    print("\nRegistering Processors\n")

    print("Registering Numeric Processor")
    stream.register_processor(numeric_processor)

    batch1: list[Any] = [
        "Hello world",
        [3.14, -1, 2.71],
        [{"log_level": "WARNING", "log_message": "Telnet access! Use ssh"
          "instead"}, {"log_level": "INFO", "log_message": "User wil"
                       "is connected"}], 42, ["Hi", "five"]]

    print(f"\nSend first batch of data: {batch1}")
    stream.process_stream(batch1)
    stream.print_processors_stats()

    print("\nRegistering other data processors"
          "\nSend the same batch again")
    stream.register_processor(text_processor)
    stream.register_processor(log_processor)
    stream.process_stream(batch1)
    stream.print_processors_stats()

    print("\nConsume some elements from the data processors: Numeric 3,"
          "Text 2, Log 1")
    for _ in range(3):
        numeric_processor.output()
    text_processor.output()
    text_processor.output()
    log_processor.output()
    stream.print_processors_stats()
