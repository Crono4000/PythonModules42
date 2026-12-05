import importlib
from importlib.metadata import version


if __name__ == "__main__":
    dependecies: list[str] = ["pandas", "numpy"]
    teach: bool = False

    print("\nREAGENT STATUS: Loading reagents...\n")

    for module in dependecies:
        try:
            importlib.import_module("pandas")
            print(f"[OK] {module} ({version(module)})")
        except Exception:
            print(f"[NOK] Missing {module}")
            teach = True

    if not teach:
        print("\npip vs Poetry:")
        print("  requirements.txt declares what to install; pip resolves it at"
              " install time.")
        print("  pyproject.toml declares the same constraints, and Poetry"
              " pins the resolved")
        print("  versions in poetry.lock so every install is identical\n")

        print("All reagents present and accounted for.")
    else:
        print("\nInstalling dependecies with pip:")
        print("python3 -m venv .venv")
        print("source .venv/bin/activate")
        for dependecy in dependecies:
            print("pip install", dependecy)
        print("python3 loading.py")

        print("")

        print("Installing dependecies with poetry:")
        print("If the project doesn't contain the pyproject.toml: poetry init")
        for dependecy in dependecies:
            print("poetry add", dependecy)
        print("poetry install")
        print("poetry run python ", "loading.py")
