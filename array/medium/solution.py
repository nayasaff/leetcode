from utils.data_structure import PriorityQueue
from collections import defaultdict

"""
Notes : 
- Diagonal are unique by i - j
Algorithm :
1. Use hash map to store sorted array of diagonal
2. Iterate over matrix and add value to sorted (ascending or descending) array in hash map 
3. Iterate over matrix and override value according to last element of array  
"""
def sortMatrix(grid) :
    hashMap = {

    }

    for row in range(len(grid)) : 
        
        for col in range(len(grid[row])) : 
            if (hashMap.get(row - col, None)) :
                hashMap[row - col].add(grid[row][col])
            else :
                queue = PriorityQueue()
                queue.add(grid[row][col])
                hashMap[row - col] = queue
        
    for row in range(len(grid)) : 
        for col in range(len(grid[row])) :  
            hashMap[row - col].print()

            if(row - col < 0) :
                grid[row][col] = hashMap[row - col].dequeue_first_element()
            else : 
                grid[row][col] = hashMap[row - col].dequeue()
        
    return grid


def diagonalSort(mat) :
    hash_map = defaultdict(list)
    length = len(mat)

    for i in range(length) :
        for j in range(len(mat[i])) :
            hash_map[i - j].append(mat[i][j])
    

    for value in hash_map.values() :
        value.sort(reverse=True)

    for i in range(length) :
        for j in range(len(mat[i])) :
            mat[i][j] = hash_map[i - j].pop()
    
    return mat



"""
This solution o (m * n log n) log n for sorting m is length of arrays
Antoher solution use hash map to count occurence of each character time complexity o (n* m) where n is average length of string
"""
def group_anagrams(strs: list[str]) -> list[list[str]]:

    hash_set = {}
    result : list[list[str]] = []

    for s in strs :

        sorted_str =  "".join(sorted(s)) 

        if hash_set.get(sorted_str ) is not None : 

            hash_set[sorted_str].append(s)
        else : 
            hash_set[sorted_str] = [s]

    
    for val in hash_set.values() : 
        result.append(val)

    return result


"""
I can create arrays for left and right
"""
def sort_array(nums: list[int]) -> list[int]:
    if len(nums )<=1 : return nums

    mid = len(nums) // 2
    left_sorted = sort_array(nums[: mid])
    right_sorted = sort_array(nums[mid:])

    return sort_array_helper(left_sorted, right_sorted)

def sort_array_helper(left: list[int], right : list[int]) :

    result = []
    left_pointer = 0
    right_pointer = 0


    while left_pointer < len(left) and right_pointer < len(right) :
        if left[left_pointer] < right[right_pointer] :
            result.append(left[left_pointer])
            left_pointer +=1

        else : 
            result.append(right[right_pointer])
            right_pointer +=1

    while left_pointer < len(left) :
        result.append(left[left_pointer])
        left_pointer +=1

    while right_pointer < len(right) : 
        result.append(right[right_pointer])
        right_pointer +=1

    return result


def sort_colors(nums : list[int]) -> list[int] :
    zero_count = 0
    one_count = 0
    two_count = 0

    for n in nums : 
        if n == 0 :
            zero_count +=1
        elif n == 1 :
            one_count +=1
        
        elif n == 2 :
            two_count +=1
    
    for i in range(len(nums)) :
        if zero_count > 0 :
            nums[i] = 0
            zero_count -=1
        
        elif one_count > 0 :
            nums[i] = 1
            one_count -=1

        else : 
            nums[i] = 2
            two_count -=1


"""
One solution is to use hash map and then mergoe sort on values of map, time complexity o(n log n), 
better one to use heapify for o (k * log n)

"""
def top_k_frequent(nums: list[int], k: int) -> list[int]:
    
    hash_set = {}
    bucket = bucket = [[] for _ in range(len(nums) +1)]

    for n in nums : 
        hash_set[n] = hash_set.get(n, 0) +1

    for key, value in hash_set.items() :
        bucket[value].append(key)

    result = []
    for i in range(len(bucket) - 1, 0, -1) :

        for n in bucket[i] :
            result.append(n)

            if len(result) == k :
                return result
        
    
def merge_sort(nums: list[int], hash_set: dict, l: int, r: int | None = None) -> list[int]:
    if l >= r:
        return nums

    m = (l + r) // 2
    merge_sort(nums, hash_set, l, m)
    merge_sort(nums, hash_set, m + 1, r)
    merge(nums, l, m, r, hash_set)
    return nums

def merge(nums : list[int], l : int, m : int ,r : int, hash_set : dict) :

    left = nums[l : m + 1]
    right = nums[m + 1 : r + 1]
    
    left_pointer = 0
    right_pointer = 0
    k = l

    while left_pointer < len(left) and right_pointer < len(right) :
        left_value = hash_set[left[left_pointer]]
        right_value = hash_set[right[right_pointer]]
        if left_value > right_value:
            nums[k] = left[left_pointer]
            left_pointer +=1
        else : 
            nums[k] = right[right_pointer]
            right_pointer +=1
        k +=1

    while left_pointer < len(left) :
        nums[k] = left[left_pointer]
        left_pointer +=1
        k += 1
    while right_pointer < len(right) :
        nums[k] = right[right_pointer]
        right_pointer +=1
        k += 1

def encode(strs : list[str]) -> str :

    result = ""

    for s in strs : 
        result += str(len(s)) + '#' + s

    return result


def decode(s : str) -> list[str] :

    result = []

    i = 0
    
    while i < len(s):
        j = i
        while s[j] != '#' :
            j += 1
        length = int(s[i:j]) # our word five, 10

        word_start = j + 1 # skip #
        word_end = word_start + length 
        result.append(s[word_start:word_end])
        i = word_end # skip i to new word

    return result

def product_except_self(nums: list[int]) -> list[int]:
    product = 1
    zeroes_count = 0

    for n in nums : 
        if n == 0 :
            zeroes_count +=1
            continue
        product *=n

    answer = []

    for n in nums : 
        if zeroes_count > 1 :
            answer.append(0)
        elif zeroes_count > 0 and n != 0 :
            answer.append(0)
        elif  n == 0:
            answer.append(product) 
        else :
            answer.append(product // n)

    return answer


def longest_consecutive(nums: list[int]) -> int:
    if(len(nums) == 0)  :
        return 0

    hash_set = {}
    longest_sequence = 1

    for n in nums : 
        hash_set[n] = n

    for n in hash_set.values() : 
   

        if hash_set.get(n -1, None) is None :
            next_number = n + 1
            current_length = 1
            while next_number in hash_set :

                if hash_set.get(next_number, None) is not None :
                    current_length += 1
    
                next_number += 1 

            longest_sequence = current_length if current_length > longest_sequence else longest_sequence

    return longest_sequence


"""
Time complexity o(n^2), space complexity o(n^2), alternative use 3 hash sets instead of nested hash sets
"""
def is_valid_sudoku(board: list[list[str]]) -> bool:

    hash_set = {}

    for i in range(len(board)) :

        for j in range(len(board[i])) :
            value = board[i][j]

            if value.strip().isdigit() and not 1 <= int(value) <= 9:
                return False
            elif value.strip().isdigit() and  1 <= int(value) <= 9 :
                sub_value = (i // 3) * 3 + (j // 3)
                if value in hash_set :
                    rows = hash_set[value]['row']
                    cols = hash_set[value]['col']
                    subs = hash_set[value]['sub']

                    if i in cols :
                        return False
                    if j in rows :
                        return False
                    if sub_value in subs :
                        return False
                    else :
                        rows.add(j)
                        cols.add(i)
                        subs.add(sub_value)
                        hash_set[value] = {"row" : rows, "col" : cols, "sub" : subs}
                else : 
                    hash_set[value] = {
                        "row" : {j}, "col" : {i}, "sub" : {sub_value}
                    }
            else : 
                continue

    return True
            

            

def max_profit( prices: list[int]) -> int:

    profit = 0

    for i in range(len(prices) -1) :
        if prices[i + 1] > prices[i] :
            profit += (prices[i + 1] - prices[i])

    return profit 


