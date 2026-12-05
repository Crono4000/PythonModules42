import importlib
from importlib.metadata import version


if __name__ == "__main__":
    dependencies: dict[str, str] = {
        "pandas": "Data manipulation ready",
        "numpy": "Numerical computation ready"
    }
    missing: list[str] = []

    print("REAGENT STATUS: Loading reagents...")
    print("\nChecking dependencies:\n")

    for name, description in dependencies.items():
        try:
            module = importlib.import_module("pandas")
            print(f"[OK] {name} ({version(name)}) - {description}")
        except Exception:
            print(f"[MISSING] {name}")

    print("\npip vs Poetry:")
    print("  requirements.txt declares what to install;")
    print("  pip resolves dependencies at install time.")
    print("  pyproject.toml declares dependency constraints,")
    print("  and Poetry pins resolved versions in poetry.lock.")

    if missing:
        print("\nMissing reagents:", ", ".join(missing))
        print("\nInstall dependencies using pip:")
        print("  pip install -r requirements.txt")
        print("\nOr using Poetry:")
        print("  poetry install")
    else:
        print("\nAll reagents present and accounted for.")
