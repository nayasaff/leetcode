

def contains_nearby_duplicate(nums: list[int], k: int) -> bool: 

    window = set()

    for i in range(len(nums)) :
        if nums[i] in window :
            return True

        window.add(nums[i])

        if len(window) > k :
            window.remove(nums[i - k]) # Remove first element

    return False


def max_profit(prices: list[int]) -> int:
    profit = 0
    window = [prices[0], -1]

    for i in range(1, len(prices)) :
        if prices[i] > window[1] and prices[i] > window[0]:
            window[1] = prices[i]

        if window[1] != -1 : 
            profit = max(profit, window[1] - window[0])
        
        if prices[i] < window[0] :
            window[0] = prices[i] # restart window
            window[1] = -1
    return profit



