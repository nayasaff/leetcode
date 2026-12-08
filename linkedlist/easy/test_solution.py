from utils.data_structure import *

def reverse_list( head: ListNode | None) -> ListNode | None:

    previous = None
    current = head
    while current is not None :

        temp = current.next

        previous = current

        current = temp

    head.next = None
    head = previous
    return head
