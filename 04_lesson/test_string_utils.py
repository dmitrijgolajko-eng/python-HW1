import pytest
from string_utils import StringUtils


@pytest.mark.string_utils
class TestCapitalize:
    @pytest.mark.parametrize(
        "input_str,expected",
        [
            # позитивные
            ("skypro", "Skypro"),
            ("SKYPRO", "Skypro"),
            ("sKyPrO", "Skypro"),
            ("04 апреля 2023", "04 апреля 2023"),  # числа и пробелы
            (" 123", " 123"),                     # пробел + числа
            # негативные
            ("", ""),                             # пустая строка
            (" ", " "),                           # строка с одним пробелом
            (None, ""),                           # None
        ],
    )
    def test_capitalize(self, input_str, expected):
        assert StringUtils.capitalize(input_str) == expected


@pytest.mark.string_utils
class TestTrim:
    @pytest.mark.parametrize(
        "input_str,expected",
        [
            # позитивные
            ("   skypro", "skypro"),
            ("\t\n  skypro", "skypro"),           # разные пробельные символы
            ("no_spaces", "no_spaces"),
            ("04 апреля 2023", "04 апреля 2023"),  # строка с пробелами внутри
            # негативные
            ("", ""),
            (" ", ""),                            # только пробелы
            (None, ""),
        ],
    )
    def test_trim(self, input_str, expected):
        assert StringUtils.trim(input_str) == expected


@pytest.mark.string_utils
class TestContains:
    @pytest.mark.parametrize(
        "string,symbol,expected",
        [
            # позитивные
            ("SkyPro", "S", True),
            ("SkyPro", "Pro", True),
            ("12345", "2", True),
            ("04 апреля 2023", "апреля", True),

            # негативные
            ("SkyPro", "U", False),
            ("", "a", False),
            (None, "a", False),
            ("test", None, False),

            # ВАЖНО: пустая подстрока теперь явно считается «не найдена»
            ("aaa", "", False),
        ],
    )
    def test_contains(self, string, symbol, expected):
        assert StringUtils.contains(string, symbol) == expected


@pytest.mark.string_utils
class TestDeleteSymbol:
    @pytest.mark.parametrize(
        "string,symbol,expected",
        [
            # позитивные
            ("SkyPro", "k", "SyPro"),
            ("SkyPro", "Pro", "Sky"),
            ("aaaa", "a", ""),                     # удалить всё
            ("test", "x", "test"),                 # символа нет
            ("04 апреля 2023", "2023", "04 апреля "),  # удалить часть
            # негативные
            ("", "a", ""),                         # пустая строка
            ("abc", "", "abc"),                    # пустой символ — не удаляем
            (None, "a", ""),                      # None строка
            ("test", None, "test"),               # None символ — не удаляем
        ],
    )
    def test_delete_symbol(self, string, symbol, expected):
        assert StringUtils.delete_symbol(string, symbol) == expected
