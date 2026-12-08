from solution import *

def test_two_sum() :

    assert two_sum([2,7,11,15], 9) == [1,2]

    assert two_sum([2,3,4], 6) == [1, 3]

    assert two_sum([-1,0], -1) == [1,2]


def test_three_sum() :
    assert three_sum([-1, 0, 1, 2, -1, -4]) == [[-1, -1, 2], [-1, 0, 1]]

    assert three_sum([0, 1, 1]) == []

    assert three_sum([0, 0, 0]) == [[0, 0, 0]]

def test_rotate() :
    nums = [1, 2, 3, 4, 5, 6, 7]
    rotate(nums, 3)
    assert nums == [5, 6, 7, 1, 2, 3, 4]

    nums = [-1, -100, 3, 99]
    rotate(nums, 2)
    assert nums == [3, 99, -1, -100]

    nums = [1, 2]
    rotate(nums, 1)
    assert nums == [2, 1]

    nums = [1, 2, 3]
    rotate(nums, 3)
    assert nums == [1, 2, 3]

    nums = [1, 2, 3]
    rotate(nums, 4)
    assert nums == [3, 1, 2]

    nums = [1, 2, 3, 4, 5, 6]
    rotate(nums, 2)
    assert nums == [5, 6, 1, 2, 3, 4]

def test_max_area():
    assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert max_area([1, 1]) == 1
    assert max_area([4, 3, 2, 1, 4]) == 16
    assert max_area([]) == 0


if __name__ == "__main__":
    test_two_sum()
    test_three_sum()
    test_rotate()
    test_max_area()