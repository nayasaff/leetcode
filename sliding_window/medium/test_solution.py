from solution import *


def test_length_of_longest_substring() :

    assert length_of_longest_substring("abcabcbb") == 3
    assert length_of_longest_substring("bbbbb") == 1
    assert length_of_longest_substring("pwwkew") == 3

def test_longest_ones() :

    assert longest_ones([1,1,1,0,0,0,1,1,1,1,0], 2) == 6
    assert longest_ones([0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1], 3) == 10

    assert longest_ones([1, 1, 1], 0) == 3
    assert longest_ones([0, 0, 0], 2) == 2
    assert longest_ones([], 1) == 0

def test_character_replacement():
    assert character_replacement("ABAB", 2) == 4
    assert character_replacement("AABABBA", 1) == 4

def test_check_inclusion():
    assert check_inclusion("ab", "eidbaooo") is True
    assert check_inclusion("ab", "eidboaoo") is False
    assert check_inclusion("abc", "ccccbbbbaaaa") is False
    assert check_inclusion("", "hello") is True
    assert check_inclusion("hello", "world") is False

def test_min_sub_array_len():
    assert min_sub_array_len(7, [2, 3, 1, 2, 4, 3]) == 2
    assert min_sub_array_len(4, [1, 4, 4]) == 1
    assert min_sub_array_len(11, [1, 1, 1, 1, 1, 1, 1, 1]) == 0
    assert min_sub_array_len(3, []) == 0

if __name__ == "__main__":
    test_length_of_longest_substring()
    test_longest_ones()
    test_character_replacement()
    test_check_inclusion()
    test_min_sub_array_len()