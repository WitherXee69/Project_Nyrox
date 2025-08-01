def types(value):

    if value.startswith('"') and value.endswith('"') or value.startswith("'") and value.endswith("'"):
        return "String"

    try:
        if int(value):
            return "Integer"
    except ValueError:
        pass

    try:
        if float(value):
            return "Float"
    except ValueError:
        pass

    return None
