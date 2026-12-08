
"""
Time complexity o(n log n), space complexity o(1) 
Use binary search on sorted array to speed up search
"""
def two_sum( numbers: list[int], target: int) -> list[int]:
    

    for i in range(len(numbers)) : 
        remaining = target - numbers[i]

        found = binary_search(numbers, remaining, i + 1)
        if found != -1 :
            return [i + 1, found + 1]
    

def binary_search(nums : list[int], target : int, low_index : int) -> bool :

    low = low_index
    high = len(nums) - 1

    while low <= high :

        middle = (low + high) //2

        if target == nums[middle] : 
            return middle
        elif target > nums[middle] :
            low = middle + 1
        else :
            high = middle -1 
    return -1 


def three_sum( nums: list[int]) -> list[list[int]]:
    result = []
    nums.sort()

    for i in range(len(nums)) :
        if nums[i] > 0 :
            break
        if i > 0 and nums[i -1] == nums[i] : 
            continue

        left = i + 1
        right = len(nums) - 1

        while left < right :
            total = nums[i] + nums[left] + nums[right]

            if total > 0 :
                right -=1
            elif total < 0 :
                left +=1
            else : 
                result.append([nums[i], nums[left], nums[right]])
                left +=1
                while left < right and nums[left] == nums[left -1] :
                    left +=1
                right -=1
                while left < right and nums[right] == nums[right + 1]:
                    right -=1
    return result


def rotate( nums: list[int], k: int) -> None: 

    if len(nums) == 0 :
        return

    if k > len(nums) :
        k = k % len(nums)
    if k == 0 or k == len(nums) :
        return
    
    reverse(nums, 0, len(nums) -1)
    reverse(nums, 0,  k -1 )
    reverse(nums, k , len(nums) -1 )
    


def reverse(nums : list[int],  left : int, right : int) :

    while right > left :

        temp = nums[left]
        nums[left] = nums[right]
        nums[right] = temp

        left +=1
        right -=1


def max_area(height: list[int]) -> int:

    max_area = 0
    start = 0
    end = len(height) - 1

    while start < end :

        new_max = min(height[start], height[end]) * (end - start)

        if new_max > max_area :
            max_area = new_max

        if height[start] > height[end] :
            end -=1
        else :
            start +=1
    return max_area

#PYTHONPATH=. python3 two_pointers/medium/test_solution.py