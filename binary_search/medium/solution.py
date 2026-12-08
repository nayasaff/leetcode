
"""
Time complexity : O(log(m) + log(n)) where m is the number of rows and n is the number of columns in the matrix.
Space complexity : O(1)
"""
def search_matrix( matrix: list[list[int]], target: int) -> bool:

    low = 0
    high = len(matrix) -1

    while low <= high :
 
        middle = (low + high) // 2

        row = matrix[middle]
        first_index = 0
        last_index = len(row) -1

        if len(row) == 0 :
            return False
        if row[first_index] == target or row[last_index] == target :
            return True
    
        if row[first_index] < target and row[last_index] > target : # in between

            while first_index < last_index :
                middle_index = (first_index + last_index) // 2

                if row[middle_index] == target :
                    return True
                elif row[middle_index] > target :
                    last_index = middle_index - 1
                else :

                    first_index = middle_index +1

            return False
        
        elif row[first_index] > target :
            high = middle - 1

        else :
            low = middle +1

    return False


def min_eating_speed(piles: list[int], h: int) -> int:

    low = 1
    high = 0
    for p in piles :

        if p > high :
            high = p

    mininmum_speed = high
    while low <= high :

        middle = (low + high) // 2

        speed = calculate_speed(piles, middle)

        if speed <= h : # too fast
            
            mininmum_speed = min(mininmum_speed, middle)
            high = middle -1
        else : 
            low = middle + 1            

    return mininmum_speed


def calculate_speed(piles: list[int], speed: int) -> int:
    hours = 0
    for p in piles:
        hours += (p + speed - 1) // speed
    return hours
        


def ship_within_days( weights: list[int], days: int) -> int:

    low = 0 # max
    high = 0 # sum 

    for w in weights :
        if w > low :
            low = w
        high += w

    mininmum_days = high
    while low <= high :

        middle = (low + high) // 2

        needed_days = calculate_days(weights, middle)

        if needed_days <= days :
            mininmum_days = min(mininmum_days, middle)
            high = middle -1
        else :
            low = middle + 1

    return mininmum_days



def calculate_days(weights : list[int] , capacity : int) :

    result = 1
    left = 0
    right = 0
    current_sum = 0
    
    while right < len(weights) :
        current_sum += weights[right]

        if current_sum > capacity :
            result += 1
            current_sum = weights[right]
            left +=1
 
        right +=1

    return result

        
def find_min(nums: list[int]) -> int:

    minimum = nums[0] 

    left = 0
    right = len(nums) -1

    while left <= right :

        middle = (left + right) //2 

        if nums[middle] > nums[right] :
            left = middle + 1
        else : 
            right = middle -1
            minimum = min(minimum, nums[middle])

    return minimum

def search(nums: list[int], target: int) -> int:

    rotation = find_min_index(nums)

    left = 0
    right = len(nums) -1
    while left <= right :

        middle = (left + right) //2

        middle_index = (middle + rotation) % len(nums)
        if nums[middle_index] == target :
            return middle_index

        if nums[middle_index] > target :
            right = middle -1

        else : 
            left = middle + 1

    return -1



def find_min_index(nums: list[int]) -> int:
    
    minimum = nums[0]
    minimum_index = 0
    left = 0
    right = len(nums) -1


    while left <= right :

        middle = (left + right) //2 

        if nums[middle] > nums[right] :
            left = middle + 1
        else : 
            right = middle -1

            if nums[middle] < minimum :
                minimum = nums[middle]
                minimum_index = middle
    return minimum_index 



class TimeMap:

    def __init__(self):
        self.hash_map = {}        

    def set(self, key: str, value: str, timestamp: int) -> None:
        val = self.hash_map.get(key, [])

        if len(val) == 0 :
            val.append({"value" : value , "timestamp" : timestamp})
            self.hash_map[key] = val
            return

        left = 0
        right = len(val) - 1

        while left <= right :

            middle = (left + right) // 2

            if val[middle].get('timestamp') == timestamp :
                return middle

            if val[middle].get('timestamp')  > timestamp :
                right  = middle - 1
            else :
                left = middle +1

        val.insert(left, {"value" : value, "timestamp" : timestamp})
        self.hash_map[key] = val

    def get(self, key: str, timestamp: int) -> str:

        val = self.hash_map.get(key, None)

        if val is None :
            return ""

        if val[0].get('timestamp') > timestamp :

            return ""

        left = 0
        right = len(val) - 1

        while left <= right :

            middle = (left + right) // 2

            if val[middle].get('timestamp') == timestamp :
                return val[middle].get("value")

            if val[middle].get('timestamp')  > timestamp :
                right  = middle - 1
            else :
                left = middle +1

        return val[left -1].get("value")
    
