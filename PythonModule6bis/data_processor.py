from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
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


class NumericProcessor(DataProcessor):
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


if __name__ == "__main__":
    print("=== Code Nexus - Data Processor ===")

    numeric = NumericProcessor()
    text = TextProcessor()
    log = LogProcessor()

    print("\nTesting Numeric Processor...")
    print(f"Trying to validate input '42': "
          f"{numeric.validate(42)}")
    print(f"Trying to validate input 'Hello': "
          f"{numeric.validate('Hello')}")

    print("Test invalid ingestion of string 'foo' "
          "without prior validation:")

    try:
        numeric.ingest("foo")
    except ValueError as error:
        print(f"Got exception: {error}")

    print(f"Processing data: {[1, 2, 3, 4, 5]}")
    numeric.ingest([1, 2, 3, 4, 5])

    print("Extracting 3 values...")
    for _ in range(3):
        output: tuple[int, str] = numeric.output()
        print(f"Numeric value {output[0]}: {output[1]}")

    print("\nTesting Text Processor...")
    print(f"Trying to validate input '42': "
          f"{text.validate(42)}")
    print(f"Trying to validate input 'Hello': "
          f"{text.validate('Hello')}")

    texts = ["Hello", "Nexus", "World"]
    print(f"Processing data: {texts}")
    text.ingest(texts)

    print("Extracting 1 value...")
    output2: tuple[int, str] = text.output()
    print(f"Text value {output2[0]}: {output2[1]}")

    print("\nTesting Log Processor...")
    print(f"Trying to validate input 'Hello': "
          f"{log.validate('Hello')}")

    logs = [{"log_level": "NOTICE", "log_message": "Connection to server"},
            {"log_level": "ERROR", "log_message": "Unauthorized access!!"}]

    print(f"Trying to validate logs: {log.validate(logs)}")
    print(f"Processing data: {logs}")
    log.ingest(logs)

    print("Extracting 2 values...")
    for _ in range(2):
        output3: tuple[int, str] = log.output()
        print(f"Log entry {output3[0]}: {output3[1]}")
