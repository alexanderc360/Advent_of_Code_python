def char_combos(chars: str, len: int):
    """
    Generate all combinations of a given length from a set of characters.

    Args:
        chars (str): The set of characters to use for combinations.
        len (int): The length of the combinations to generate.
    """
    if len == 0:
        return [""]
    else:
        prev_combos = char_combos(
            chars,
            len - 1,
        )
        return [c + x for c in chars for x in prev_combos]


def sort_dict_by_values(values: dict, reverse: bool = False):
    return dict(sorted(values.items(), key=lambda item: item[1], reverse=reverse))


# __all__ = ["char_combos"]
# __all__ is a list of public objects of that module, as interpreted by import *
