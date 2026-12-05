from .dark_spellbook import dark_spell_allowed_ingredients


def dark_validate_ingredients(ingredients: str) -> str:
    allowed = dark_spell_allowed_ingredients()

    if len([ingredient in ingredients.lower() for ingredient in allowed]) > 0:
        return f"{ingredients} - VALID"

    return f"{ingredients} - INVALID"
