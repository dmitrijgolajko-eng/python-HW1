class StringUtils:
    @staticmethod
    def capitalize(string: str | None) -> str:
        if string is None:
            return ""
        return string.capitalize()

    @staticmethod
    def trim(string: str | None) -> str:
        if string is None:
            return ""
        return string.lstrip()

    @staticmethod
    def contains(string: str | None, symbol: str | None) -> bool:
        if string is None or symbol is None:
            return False
        return symbol in string

    @staticmethod
    def delete_symbol(string: str | None, symbol: str | None) -> str:
        if string is None:
            return ""
        if symbol is None:
            return string
        return string.replace(symbol, "")
