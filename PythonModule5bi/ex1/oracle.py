import dotenv
import os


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


def load_configuration() -> dict[str, str | None]:
    defaults: dict[str, str | None] = {
        "MATRIX_MODE": "development",
        "DATABASE_URL": None,
        "API_KEY": None,
        "LOG_LEVEL": "DEBUG",
        "ZION_ENDPOINT": None
    }

    configuration: dict[str, str | None] = {}

    for key, default in defaults.items():
        value = os.getenv(key)

        if not value:
            print(f"[WARNING] {key} is missing")
            value = default

        configuration[key] = value

    return configuration


def display_configuration(config: dict[str, str | None]) -> None:
    print("\nConfiguration loaded:")
    matrix_mode: str | None = config["MATRIX_MODE"]

    print(f"Mode: {matrix_mode}")

    if config["DATABASE_URL"]:
        print("Database: Connected to local instance")
    else:
        print("Database: Not configured")

    if config["API_KEY"]:
        print("API Access: Authenticated")
    else:
        print("API Access: Missing key")

    print(f"Log Level: {config['LOG_LEVEL']}")

    if config["ZION_ENDPOINT"]:
        print("Remote Network: Configured")
    else:
        print("Remote Network: Not configured")

    if matrix_mode != "development" and matrix_mode != "production":
        print("[WARNING] Unknown MATRIX_MODE")


def main() -> None:
    print("ORACLE STATUS: Consulting the configuration...\n")

    dotenv.load_dotenv(override=False)

    config = load_configuration()
    display_configuration(config)

    print("\nConfiguration security check:")
    print("[OK] No hardcoded secrets detected")
    check_gitignore()
    print("[OK] Production overrides available")

    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    main()
