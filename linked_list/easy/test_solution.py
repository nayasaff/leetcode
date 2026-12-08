
from solution import *
from utils.data_structure import *




def create_linked_list(values: list[int]) -> ListNode | None:
    if not values:
        return None

    head = ListNode(key=values[0])
    current = head
    for value in values[1:]:
        current.next = ListNode(key=value)
        current = current.next
    return head


def linked_list_values(head: ListNode | None) -> list[int]:
    values = []
    while head is not None:
        values.append(head.key)
        head = head.next
    return values


def test_reverse_list():
    head = create_linked_list([1, 2, 3, 4, 5])

    reversed_head = reverse_list(head)
  
    assert linked_list_values(reversed_head) == [5,4, 3, 2, 1]

    head = create_linked_list([1, 2])

    reversed_head = reverse_list(head)
  
    assert linked_list_values(reversed_head) == [2, 1]


    assert reverse_list(None) is None






if __name__ == "__main__":
    test_reverse_list()
