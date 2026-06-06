"""Tests for string_utils module."""

import pytest

from src.string_utils import (
    caesar_cipher,
    capitalize_words,
    count_consonants,
    count_vowels,
    extract_emails,
    find_common_prefix,
    is_palindrome,
    levenshtein_distance,
    reverse,
    slugify,
    truncate,
    wrap_text,
)


class TestReverse:
    def test_basic(self):
        assert reverse("hello") == "olleh"

    def test_empty(self):
        assert reverse("") == ""

    def test_single_char(self):
        assert reverse("a") == "a"

    def test_palindrome(self):
        assert reverse("racecar") == "racecar"


class TestIsPalindrome:
    def test_simple(self):
        assert is_palindrome("racecar") is True

    def test_with_spaces_and_punctuation(self):
        assert is_palindrome("A man, a plan, a canal: Panama") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_empty(self):
        assert is_palindrome("") is True

    def test_mixed_case(self):
        assert is_palindrome("Madam") is True


class TestCapitalizeWords:
    def test_basic(self):
        assert capitalize_words("hello world") == "Hello World"

    def test_already_capitalized(self):
        assert capitalize_words("Hello World") == "Hello World"

    def test_single_word(self):
        assert capitalize_words("hello") == "Hello"

    def test_empty(self):
        assert capitalize_words("") == ""


class TestCountVowels:
    def test_basic(self):
        assert count_vowels("hello") == 2

    def test_all_vowels(self):
        assert count_vowels("aeiou") == 5

    def test_no_vowels(self):
        assert count_vowels("xyz") == 0

    def test_mixed_case(self):
        assert count_vowels("HELLO") == 2


class TestCountConsonants:
    def test_basic(self):
        assert count_consonants("hello") == 3

    def test_no_consonants(self):
        assert count_consonants("aeiou") == 0

    def test_with_numbers(self):
        assert count_consonants("h3llo") == 3


class TestTruncate:
    def test_no_truncation_needed(self):
        assert truncate("hi", 10) == "hi"

    def test_truncation(self):
        assert truncate("hello world", 8) == "hello..."

    def test_exact_length(self):
        assert truncate("hello", 5) == "hello"

    def test_max_length_less_than_suffix(self):
        assert truncate("hello world", 2) == "he"

    def test_negative_max_length(self):
        with pytest.raises(ValueError, match="non-negative"):
            truncate("hello", -1)

    def test_custom_suffix(self):
        assert truncate("hello world", 8, suffix="~") == "hello w~"


class TestSlugify:
    def test_basic(self):
        assert slugify("Hello World") == "hello-world"

    def test_special_chars(self):
        assert slugify("Hello, World! 2024") == "hello-world-2024"

    def test_multiple_spaces(self):
        assert slugify("  hello   world  ") == "hello-world"

    def test_underscores(self):
        assert slugify("hello_world") == "hello-world"


class TestExtractEmails:
    def test_single_email(self):
        assert extract_emails("Contact us at test@example.com") == ["test@example.com"]

    def test_multiple_emails(self):
        text = "Email a@b.com or c@d.org"
        assert extract_emails(text) == ["a@b.com", "c@d.org"]

    def test_no_emails(self):
        assert extract_emails("no emails here") == []


class TestCaesarCipher:
    def test_basic_shift(self):
        assert caesar_cipher("abc", 1) == "bcd"

    def test_wrap_around(self):
        assert caesar_cipher("xyz", 3) == "abc"

    def test_uppercase(self):
        assert caesar_cipher("ABC", 1) == "BCD"

    def test_non_alpha_unchanged(self):
        assert caesar_cipher("a1b!", 1) == "b1c!"

    def test_negative_shift(self):
        assert caesar_cipher("bcd", -1) == "abc"


class TestLevenshteinDistance:
    def test_same_strings(self):
        assert levenshtein_distance("abc", "abc") == 0

    def test_one_insertion(self):
        assert levenshtein_distance("abc", "abcd") == 1

    def test_one_deletion(self):
        assert levenshtein_distance("abcd", "abc") == 1

    def test_one_substitution(self):
        assert levenshtein_distance("abc", "aXc") == 1

    def test_empty_string(self):
        assert levenshtein_distance("", "abc") == 3

    def test_both_empty(self):
        assert levenshtein_distance("", "") == 0

    def test_completely_different(self):
        assert levenshtein_distance("abc", "xyz") == 3


class TestWrapText:
    def test_basic(self):
        result = wrap_text("hello world foo bar", 11)
        assert result == "hello world\nfoo bar"

    def test_single_word(self):
        assert wrap_text("hello", 10) == "hello"

    def test_invalid_width(self):
        with pytest.raises(ValueError, match="positive"):
            wrap_text("hello", 0)

    def test_empty_string(self):
        assert wrap_text("", 10) == ""


class TestFindCommonPrefix:
    def test_basic(self):
        assert find_common_prefix(["prefix_a", "prefix_b", "prefix_c"]) == "prefix_"

    def test_no_common(self):
        assert find_common_prefix(["abc", "xyz"]) == ""

    def test_empty_list(self):
        assert find_common_prefix([]) == ""

    def test_single_string(self):
        assert find_common_prefix(["hello"]) == "hello"

    def test_identical_strings(self):
        assert find_common_prefix(["aaa", "aaa"]) == "aaa"
