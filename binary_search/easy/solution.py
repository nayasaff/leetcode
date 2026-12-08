def search(nums: list[int], target: int) -> int: 

    left = 0
    right = len(nums) -1

    while left <= right :

        middle = (right + left) //2

        if nums[middle] == target :
            return middle

        if nums[middle] > target :
            right = middle -1

        else : 
            left = middle + 1

    return -1


def search_insert(nums: list[int], target: int) -> int:

    left = 0
    right = len(nums) -1

    while left <= right :

        middle = (right + left) //2

        if nums[middle] == target :
            return middle

        if nums[middle] > target :
            right = middle -1

        else : 
            left = middle + 1

    return left


def my_sqrt(x : int) -> int :

    if x == 0 or x == 1 : 
        return x
    left = 0
    right = x

    result = 0

    while left <= right :
        middle = left + (right - left) // 2

        val = middle * middle
        if val == x :
            return middle
        elif val > x :
            right = middle -1

        else :
            left = middle + 1
            result = middle

    return result