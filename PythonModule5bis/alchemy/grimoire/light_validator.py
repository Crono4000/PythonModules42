from .light_spellbook import light_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    allowed = light_spell_allowed_ingredients()

    if len([ingredient in ingredients.lower() for ingredient in allowed]) > 0:
        return f"{ingredients} - VALID"

    return f"{ingredients} - INVALID"
