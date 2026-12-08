from solution import *



def test_group_anagrams():
  normalize = lambda groups: sorted(sorted(group) for group in groups)

  result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])

  assert normalize(result) == normalize([
      ["eat", "tea", "ate"],
      ["tan", "nat"],
      ["bat"],
  ])

  assert group_anagrams([""]) == [['']]
  assert group_anagrams(["a"]) == [["a"]]


def test_sort_array() :
  assert sort_array([5,2,3,1]) == [1,2,3,5]
  assert sort_array([5,1,1,2,0,0]) == [0,0,1,1,2,5]

def test_sort_colors():
   result1= [2,0,2,1,1,0]
   sort_colors(result1)
   assert result1 == [0,0,1,1,2,2]

   result2 = [2, 0, 1]
   sort_colors(result2) 
   assert result2 == [0,1,2]

def test_top_k_frequent() :

  assert top_k_frequent([1,1,1,2,2,3], 2) ==  [1,2]
  assert top_k_frequent([1],1) == [1]
  assert top_k_frequent([1,2,1,2,1,2,3,1,3,2],2) ==  [1,2]

def test_encode_and_decode_string() :
  str1 = ["Hello","World"]
  output1 = encode(str1)
  assert decode(output1) == str1

  str2 = [""]
  output2 = encode(str2)
  assert decode(output2) == str2

  str3 = ["we","say",":","yes","!@#$%^&*()"]
  output3 = encode(str3)
  assert decode(output3) == str3


def test_product_except_self() :
  assert product_except_self([1,2,3,4]) == [24,12,8,6]

  assert product_except_self([-1,1,0,-3,3]) == [0,0,9,0,0]

def test_longest_consecutive() :

  assert longest_consecutive([100,4,200,1,3,2]) == 4
  assert longest_consecutive([0,3,7,2,5,8,4,6,0,1]) == 9
  assert longest_consecutive([1,0,1,2]) == 3

def test_is_valid_sudoku():
    valid_board = [
        ["5", "3", ".", ".", "7", ".", ".", ".", "."],
        ["6", ".", ".", "1", "9", "5", ".", ".", "."],
        [".", "9", "8", ".", ".", ".", ".", "6", "."],
        ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
        ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
        ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
        [".", "6", ".", ".", ".", ".", "2", "8", "."],
        [".", ".", ".", "4", "1", "9", ".", ".", "5"],
        [".", ".", ".", ".", "8", ".", ".", "7", "9"],
    ]

    assert is_valid_sudoku(valid_board) is True

    duplicate_in_row = [
        ["8", "3", ".", ".", "7", ".", ".", ".", "."],
        ["6", ".", ".", "1", "9", "5", ".", ".", "."],
        [".", "9", "8", ".", ".", ".", ".", "6", "."],
        ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
        ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
        ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
        [".", "6", ".", ".", ".", ".", "2", "8", "."],
        [".", ".", ".", "4", "1", "9", ".", ".", "5"],
        [".", ".", ".", ".", "8", ".", ".", "7", "9"],
    ]

    assert is_valid_sudoku(duplicate_in_row) is False

    duplicate_in_column = [row[:] for row in valid_board]
    duplicate_in_column[1][0] = "5"
    assert is_valid_sudoku(duplicate_in_column) is False

    duplicate_in_subgrid = [row[:] for row in valid_board]
    duplicate_in_subgrid[2][2] = "5"
    assert is_valid_sudoku(duplicate_in_subgrid) is False

def test_max_profit():
    assert max_profit([7, 1, 5, 3, 6, 4]) == 7
    assert max_profit([7, 6, 4, 3, 1]) == 0
    assert max_profit([1, 2, 3, 4, 5]) == 4
    assert max_profit([]) == 0



if __name__ == "__main__":
    test_group_anagrams()
    test_sort_array()
    test_sort_colors()
    test_top_k_frequent()
    test_encode_and_decode_string()
    test_product_except_self()
    test_longest_consecutive()
    test_is_valid_sudoku()
    test_max_profit()


# PYTHONPATH=. python3 array/medium/test_array_solution.py