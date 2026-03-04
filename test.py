import pytest
# from lookup_dictionary import LookupDictionary
from util import place_pinyin_accent

# @pytest.fixture
# def lookup_dictionary():
#     lookup_dict = LookupDictionary()

#     return lookup_dict

@pytest.mark.parametrize(
    "input, expected", [
        ("abc", None),
        ("zhang3", "zhǎng"),
        ("lu:4", "lǜ"),
    ]
)
def test_place_pinyin_accent(input, expected):
    res = place_pinyin_accent(input)
    assert res == expected
