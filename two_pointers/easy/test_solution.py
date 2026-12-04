from solution import *

def test_is_palindrome() :

    assert is_palindrome("A man, a plan, a canal: Panama") == True

    assert is_palindrome("race a car") == False

    assert is_palindrome(" ") == True


def test_reverse_string() :
    str1 = ["h","e","l","l","o"]
    reverse_string(str1)
    assert str1 == ["o","l","l","e","h"]

    str2 = ["H","a","n","n","a","h"]
    reverse_string(str2)
    assert str2 == ["h","a","n","n","a","H"]

def test_valid_palindrome_ii():
    assert valid_palindrome_ii("aba") == True
    assert valid_palindrome_ii("abca") == True
    assert valid_palindrome_ii("abc") == False


def test_merge_alternately() :

    assert merge_alternately("abc", "pqr") == "apbqcr"
    assert merge_alternately("ab", "pqrs") == "apbqrs"
    assert merge_alternately("abcd", "pq") == "apbqcd"

def test_merge() :
    nums1 = [1, 2, 3, 0, 0, 0]
    nums2 = [2, 5, 6]
    merge(nums1, 3, nums2, 3)
    assert nums1 == [1, 2, 2, 3, 5, 6]

    nums1 = [1]
    nums2 = []
    merge(nums1, 1, nums2, 0)
    assert nums1 == [1]

    nums1 = [0]
    nums2 = [1]
    merge(nums1, 0, nums2, 1)
    assert nums1 == [1]

    nums1 = [1,2,4,5,6,0]
    nums2 = [1]
    merge(nums1, 5, nums2, 1)

    assert nums1 == [1, 1, 2, 4, 5, 6]

if __name__ == "__main__":
    test_is_palindrome()
    test_reverse_string()
    test_valid_palindrome_ii()
    test_merge_alternately()
    test_merge()