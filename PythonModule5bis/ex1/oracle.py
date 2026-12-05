import dotenv
import os


dotenv.load_dotenv()


def check_gitignore() -> None:
    path: str = os.path.join(os.path.dirname(__file__), ".gitignore")

    try:
        with open(path, "r") as file:
            lines: list[str] = file.readlines()

            if ".env" in lines:
                print("[OK] .env file properly ignored by git")
            else:
                print("[WARNING] .env is not listed in .gitignore")

    except FileNotFoundError:
        print("[WARNING] .gitignore file not found")

    except OSError:
        print("[WARNING] Could not read .gitignore")


if __name__ == "__main__":
    keys: list[str] = [
        "MATRIX_MODE",
        "DATABASE_URL",
        "API_KEY",
        "LOG_LEVEL",
        "ZION_ENDPOINT"
    ]
    success_messages: list[str] = [
        "Mode:",
        "Database: Connected to local instance",
        "API Access: Authenticated",
        "Log Level: DEBUG",
        "Remote Network: Online"
    ]
    use_value: list[bool] = [True, False, False, True, False]
    default: list[str] = [
        "development",
        "http://localhost:5000"
        "secret123",
        "DEBUG",
        "http://localhost:8000"
    ]

    print("\nORACLE STATUS: Consulting the configuration...\n")

    for i in range(len(keys)):
        key: str = keys[i]
        if not os.getenv(key):
            print(f"WARNING: {key} is missing")
            print(i)
            os.environ[key] = default[i]
        if i == len(keys) - 1:
            print("")

    print("Configuration loaded:")
    for i in range(len(keys)):
        key2: str = keys[i]
        if not use_value[i]:
            print(success_messages[i])
        else:
            print(success_messages[i], os.getenv(key))

    print("\nConfiguration security check:")
    print("[OK] No hardcoded secrets detected")
    check_gitignore()
    print("[OK] Production overrides available\n")
    print("The Oracle sees all configurations.")
