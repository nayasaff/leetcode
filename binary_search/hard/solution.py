def find_median_sorted_arrays( nums1: list[int], nums2: list[int]) -> float:

    total = (len(nums1) + len(nums2)) 
    half = total // 2

    bottom = nums1
    top = nums2

    if len(nums1) > len(nums2) :
        bottom = nums2
        top = nums1

    left = 0
    right = len(bottom) - 1
    max_value = (10**6  + 1) 
    min_value = (-10** 6 -1)

    while True:

        bottom_middle = (left + right ) //2

        top_middle = half - bottom_middle - 2


        new_small_middle = bottom_middle + 1
        bottom_right =  max_value if new_small_middle  >= len(bottom)  else bottom[new_small_middle]
        bottom_left = min_value if bottom_middle < 0 else bottom[bottom_middle]

        new_bigger_middle = top_middle + 1
        top_right = max_value if new_bigger_middle >= len(top) else top[new_bigger_middle]
        top_left = min_value if top_middle < 0 else top[top_middle]

        if top_left <= bottom_right and bottom_left <= top_right :

            if total % 2 == 0 : 
 
                return (max(top_left, bottom_left) + min(top_right, bottom_right)) /2
            else :

                return min(top_right, bottom_right)

        elif bottom_left > top_right :
            right = bottom_middle -1
            
        else : 
            left = bottom_middle + 1


        