def isInvaild(name: str):
    if name in (':', '/', '>') or name.endswith('.') or name.strip() == '':
        return True

    return False