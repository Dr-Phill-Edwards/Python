def IsInt(number: str) -> tuple[int, bool]:
    value = None
    ok = True
    try: value = int(number)
    except ValueError: ok = False
    return value, ok