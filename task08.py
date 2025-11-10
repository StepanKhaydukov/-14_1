def string_sort(string: str) -> str:
    """Sort characters in a string in alphabetical order."""
    list_of_symbols = list(string)
    list_of_symbols.sort()
    new_string = ''.join(list_of_symbols)
    return new_string