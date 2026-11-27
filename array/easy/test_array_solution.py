
from solution import *


def test_concatenation_of_array() :
    nums = [1, 2, 3]
    result = concatenation_of_array(nums)
    assert result == [1, 2, 3, 1, 2, 3]

    nums2 = [1,3,2,1]
    result2 = concatenation_of_array(nums2)
    assert result2 == [1,3,2,1,1,3,2,1]

def test_contains_duplication() :
    nums = [1, 2, 3, 3]
    result = contains_duplication(nums)
    assert result == True

    nums2 = [1, 2, 3, 4]
    result2 = contains_duplication(nums2)
    assert result2 == False

def test_valid_anagram() :
    s = "anagram"
    t = "nagaram"
    result = valid_anagram(s, t)
    assert result == True

    s2 = "rat"
    t2 = "car"
    result2 = valid_anagram(s2, t2)
    assert result2 == False

def test_two_sum() :
    nums = [2, 7, 11, 15]
    target = 9
    result = two_sum(nums, target)

    assert result == [0, 1]

    nums2 = [3, 2, 4]
    target2 = 6
    result2 = two_sum(nums2, target2)
    assert result2 == [1, 2]

    nums3 = [3, 3]
    target3 = 6
    result3 = two_sum(nums3, target3)
    assert result3 == [0, 1]

def test_longest_common_prefix() :
    assert longest_common_prefix(["flower", "flow", "flight"]) == "fl"
    assert longest_common_prefix(["dog", "racecar", "car"]) == ""




def test_remove_element() :
    nums = [3,2,2,3]
    val = 3
    result = remove_element(nums, val)

    assert result == 2

    nums2 = [0,1,2,2,3,0,4,2]
    val2 = 2

    result2 = remove_element(nums2, val2)
    assert result2 ==  5


def test_majority_element() : 
    nums = [3,2,3]
    result = majority_element(nums)
    assert result == 3

    nums2 = [2,2,1,1,1,2,2]
    result2 = majority_element(nums2)
    assert result2 ==  2

def test_hash_set():
    # 1. Example sequence
    my_hash_set = MyHashSet()
    my_hash_set.add(1)      
    my_hash_set.add(2)          
    assert my_hash_set.contains(1) is True
    assert my_hash_set.contains(3) is False
    my_hash_set.add(2)          # duplicate should be ignored; set = [1, 2]
    assert my_hash_set.contains(2) is True
    my_hash_set.remove(2)       # set = [1]
    assert my_hash_set.contains(2) is False
    assert my_hash_set.contains(1) is True

def test_hash_map():
    # 1. Example sequence
    my_hash_map = MyHashMap()
    my_hash_map.put(1, 1)  
    my_hash_map.put(2, 2)  
    assert my_hash_map.get(1) == 1
    assert my_hash_map.get(3) == -1
    my_hash_map.put(2, 1)     
    assert my_hash_map.get(2) == 1
    my_hash_map.remove(2)    
    assert my_hash_map.get(2) == -1
    assert my_hash_map.get(1) == 1


if __name__ == "__main__":
    test_concatenation_of_array()
    test_contains_duplication()
    test_valid_anagram()
    test_two_sum()
    test_longest_common_prefix()
    test_remove_element()
    test_majority_element()
    test_hash_set()
    test_hash_map()


# Command python3 array/easy/test_array_solution.py