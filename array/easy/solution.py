from collections import defaultdict
from utils.data_structure import *

"""
If interviews are concatenation of n time, 
for i in range(n) :
    for n in nums :
        result.append(n)
Which will be O(n*k) => O(n)       
"""
def concatenation_of_array(nums : list[int]) -> list[int] :
    length = len(nums)
    result = []
    for i in range(len(nums)) :
        result.insert(i, nums[i])
        result.insert(i + length, nums[i])
    return result



"""
Alternative use set instead of dict. 
set is unique items {item1, item2, item3} while dict is key value pair {key1: value1, key2: value2}
in memory set uses less than dict.
"""
def contains_duplication(nums : list[int]) -> bool :
    hash_map = {}

    for n in nums : 
        if hash_map.get(n) :
            return True

        hash_map[n] = True

    return False

"""
Alternative sort two strings o(nlogn) and compare two strings. space is o(1)
"""
def valid_anagram(s : str, t : str) -> bool :
    if len(s) != len(t) :
        return False

    hash_map = {}

    for i in range(len(s)) :
        hash_map[s[i]] = hash_map.get(s[i], 0) + 1
        hash_map[t[i]] = hash_map.get(t[i], 0) - 1

    for value in hash_map.values() :
        if value != 0 :
            return False

    return True


def two_sum(nums : list[int], target : int) -> list[int] :
    hash_map = {}

    for i in range(len(nums)) : 

        remaining =  target - nums[i]

        if hash_map.get(remaining) is not None :
            return [hash_map.get(remaining), i]

        hash_map[nums[i]] = i


"""
time complexity o (n* m) where m is minimum length of string
"""
def longest_common_prefix(strs : list[str]) -> str :

    if(len(strs) == 0 ) : return ''

    prefix : str = ''
    first_element = strs[0]

    for i in range(len(first_element)) : 
        for s in strs :
            if len(s) <= i :
                return prefix

            if first_element[i] != s[i] :
                return prefix

        prefix += first_element[i]

    return prefix



def remove_element(nums: list[int], val: int) -> int:

    right_pointer = len(nums) -1
    left_pointer = 0


    while right_pointer >= left_pointer :
        if nums[left_pointer] == val and nums[right_pointer] != val:
            temp = nums[right_pointer]
            nums[right_pointer] = nums[left_pointer]
            nums[left_pointer] = temp


        elif nums[right_pointer] == val  and nums[left_pointer] == val :
            right_pointer -=1
        else :
            left_pointer +=1

    


    return left_pointer
        

"""
For space complexity o(1) use Boyer-Moore Voting Algorithm
When we see the candidate, we increment the count; otherwise, we decrement it. 
When the count reaches 0, we pick a new candidate. Since the majority element appears more than half the time, 
it will survive this elimination process and remain as the final candidate.
"""
def majority_element(nums: list[int]) -> int :

    hash_set = {}

    for n in nums : 

        hash_set[n] = hash_set.get(n, 0) + 1


    for key, value in hash_set.items(): 

        if value > len(nums) / 2 :
            return key

    return


"""
Other solution is to use linked list (chaining) to make it o(1) for look up
"""
class MyHashSet:
    array = []
    def __init__(self):
        self.array = [] 

    def add(self, key: int) -> None:        
        if not self.contains(key) :
            self.array.append(key)

    def remove(self, key: int) -> None:
        if self.contains(key) :
            self.array.remove(key)

    def contains(self, key: int) -> bool:
        key_exist = False
        for n in self.array :
            if n == key :
                key_exist = True
                break
        return key_exist

class MyHashMap:

    def __init__(self):
        self.array = [ListNode() for i in range(1000)]

    def put(self, key: int, value: int) -> None:
        
        index = key % len(self.array)

        curr = self.array[index]

        while curr.next : 
            if curr.next.key == key :
                curr.next.value = value
                return
            curr = curr.next
        curr.next = ListNode(key, value)
      

    def get(self, key: int) -> int:
        index = key % len(self.array)

        curr = self.array[index].next

        while curr : 
            if curr.key == key :
                return curr.value
            curr = curr.next

        return -1

    def remove(self, key: int) -> None:
        index = key % len(self.array)

        curr = self.array[index]

        while curr and curr.next : 
            # Stop at before pointer
            if curr.next.key == key :
                curr.next = curr.next.next
                return
            curr = curr.next


