def length_of_longest_substring(s: str) -> int:

    maximum = 0

    my_set = set()
    pointer = 0
    for char in s :
        
        if char in my_set :

            while char in my_set:
                my_set.remove(s[pointer])
                pointer += 1


        my_set.add(char)
        maximum = max(maximum, len(my_set))
    return maximum


def longest_ones(nums: list[int], k: int) -> int:
    left = 0
    counts = {1: 0, 0: 0}
    result = 0

    for right in range(len(nums)):
        counts[nums[right]] += 1

        while counts[0] > k:
            counts[nums[left]] -= 1
            left += 1

        result = max(result, right - left + 1)

    return result


def character_replacement(s: str, k: int) -> int:

    left = 0
    counts = {}
    result = 0
    for right in range(len(s)):

        counts[s[right]] = counts.get(s[right], 0) + 1

        if len(counts) > k and (right - left + 1) - max(counts.values()) > k:
            counts[s[left]] -= 1
            if counts[s[left]] == 0:
                del counts[s[left]]
            left += 1

        result = max(result, right - left + 1)

    return result


def check_inclusion(s1: str, s2: str) -> bool:

    if len(s1) > len(s2):

        return False

    need = [0] * 26
    window = [0] * 26

    for ch in s1:
        need[ord(ch) - ord('a')] += 1

    k = len(s1)

    for right in range(len(s2)):
        # add the character entering the window
        window[ord(s2[right]) - ord('a')] += 1

        # remove the character leaving the window (keeps size at k)
        if right >= k:
            window[ord(s2[right - k]) - ord('a')] -= 1

        if window == need:
            return True

    return False


def min_sub_array_len(target: int, nums: list[int]) -> int:

    left = 0
    sum = 0
    for right in range(len(nums)) :

        if sum == target :
            return (right - left) + 1

        elif sum > target :
            sum -= nums[left]
            left +=1

        sum += nums[right]

    return 0