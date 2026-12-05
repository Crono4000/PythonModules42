import traceback


def main() -> None:
    print("=== Kaboom 1 ===")
    print("Access to alchemy/grimoire/dark_spellbook.py directly")
    print("Test import now - THIS WILL RAISE AN UNCAUGHT EXCEPTION")

    try:
        from alchemy.grimoire.dark_spellbook import dark_spell_record

        result = dark_spell_record("Dark Fantasy", "bats and frogs")
        print(f"Testing record dark spell: {result}")
    except ImportError:
        print(traceback.format_exc())


if __name__ == "__main__":
    main()
