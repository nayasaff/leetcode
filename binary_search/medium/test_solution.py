from solution import *


def test_search_matrix():
    matrix = [
        [1, 3, 5, 7],
        [10, 11, 16, 20],
        [23, 30, 34, 50],
    ]

    assert search_matrix(matrix, 3) is True
    assert search_matrix(matrix, 13) is False


def test_min_eating_speed():
    assert min_eating_speed([3, 6, 7, 11], 8) == 4
    assert min_eating_speed([30, 11, 23, 4, 20], 5) == 30
    assert min_eating_speed([30, 11, 23, 4, 20], 6) == 23


def test_ship_within_days():
    assert ship_within_days([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5) == 15
    assert ship_within_days([3, 2, 2, 4, 1, 4], 3) == 6


def test_find_min():
    assert find_min([2,1]) == 1
    assert find_min([4, 5, 6, 7, 0, 1, 2]) == 0
    assert find_min([11, 13, 15, 17]) == 11


def test_search():
    assert search([5,1,3], 5) == 0
    assert search([4, 5, 6, 7, 0, 1, 2], 3) == -1
    assert search([1], 0) == -1
    assert search([1, 3], 3) == 1


def test_time_map():
    time_map = TimeMap()
    
    time_map.set("foo", "bar", 1)
    assert time_map.get("foo", 1) == "bar"
    assert time_map.get("foo", 3) == "bar"

    time_map.set("foo", "bar2", 4)
    assert time_map.get("foo", 4) == "bar2"
    assert time_map.get("foo", 5) == "bar2"
    assert time_map.get("foo", 3) == "bar"

    assert time_map.get("foo", 0) == ""
    assert time_map.get("missing", 1) == ""


if __name__ == "__main__":
    test_search_matrix()
    test_min_eating_speed()
    test_ship_within_days()
    test_find_min()
    test_search()
    test_time_map()



