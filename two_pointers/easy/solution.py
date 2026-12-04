"""
Time complexity 
"""
def is_palindrome(s : str) -> bool :

    left = 0
    right = len(s) - 1
    while left < right : 
        left_char = s[left].lower()
        right_char = s[right].lower()

        if not left_char.isalnum() :
            left +=1
            continue

        if not right_char.isalnum() :
            right -=1
            continue
        if left_char != right_char : 
            return False

        left +=1
        right -=1


    return True



def reverse_string(s : list[str]) -> None :
    left = 0
    right = len(s) -1

    while left < right : 
        temp = s[left]

        s[left] = s[right]
        s[right] = temp
        left +=1
        right -=1

"""
Time complexity o(n), space complexity o(1)
"""
def valid_palindrome_ii(s : str) -> bool :
    left = 0
    right = len(s) -1


    while left <= right : 
        left_char = s[left]
        right_char = s[right]

        if left_char != right_char :

            is_left_palindrome = True
            is_right_palindrome =True
            l, r = left, right
            while l + 1 <= r :
                if s[l + 1] != s[r] :
                    is_left_palindrome = False
                    break
                l +=1
                r -=1
            l, r = left, right
            while r - 1 >= l :
                if s[r - 1] != s[l] :
                    is_right_palindrome = False
                    break
                l +=1
                r -=1

            return is_left_palindrome or is_right_palindrome

        left +=1
        right -=1
      

    return True


def merge_alternately(word1: str, word2: str) -> str:

    word1_pointer = 0
    word2_pointer = 0
    result = ""
    # at least one condition pass to keep loop running
    while word1_pointer < len(word1) or word2_pointer < len(word2) :

        if word1_pointer < len(word1) :
            result += word1[word1_pointer]

        if word2_pointer < len(word2) :
            result += word2[word2_pointer]

        word1_pointer +=1
        word2_pointer +=1

    return result

def merge(nums1: list[int], m: int, nums2: list[int], n: int) -> None:

    if len(nums2) == 0 : 
        return nums1

    pointer1 = 0
    pointer2 = 0

    while  pointer2 < n :

        if pointer1 >= m + pointer2 :
            nums1[pointer1] = nums2[pointer2]
            pointer2 += 1
        # this comes seond to handle array all negative numbers
        elif nums2[pointer2] < nums1[pointer1] : 

            temp = nums1[pointer1]

            nums1[pointer1] = nums2[pointer2]

            new_pointer =  pointer1 + 1
            # Check if it is padding
            while new_pointer < m + pointer2 :

                new_temp = nums1[new_pointer ]
                nums1[new_pointer] = temp
                temp = new_temp

                new_pointer +=1

            nums1[new_pointer] = temp

            pointer2 +=1


        pointer1 +=1

        