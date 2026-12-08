from solution import *

def test_search():

    assert search([-1,0,3,5,9,12], 9) == 4
    assert search([-1,0,3,5,9,12], 2) == -1

def test_search_insert():
    assert search_insert([1,3,5,6], 5) == 2
    assert search_insert([1,3,5,6], 2) == 1
    assert search_insert([1,3,5,6], 7) == 4
    assert search_insert([1,3,5,6], 0) == 0

def test_my_sqrt():
    assert my_sqrt(4) == 2
    assert my_sqrt(8) == 2

if __name__ == "__main__":
    test_search()
    test_search_insert()
    test_my_sqrt()