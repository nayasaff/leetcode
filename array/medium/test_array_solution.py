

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


if __name__ == "__main__":
    test_group_anagrams()
    test_sort_array()
    test_sort_colors()
    test_top_k_frequent()
    test_encode_and_decode_string()


# Command python3 array/medium/test_array_solution.py