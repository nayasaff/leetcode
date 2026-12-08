from utils.data_structure import *

def reverse_list( head: ListNode | None) -> ListNode | None:

    if head is None :
        return None

    previous = None
    current = head
    while current is not None :

        temp = current.next
        current.next = previous
        previous = current

        current = temp

    head.next = None
    head = previous
    return head


def  merge_two_lists( list1: ListNode | None, list2: ListNode | None) -> ListNode | None:

    curr1 = list1
    curr2 = list2

    while curr1 and curr2 :

        if curr1.value >= curr2.value :
            temp = curr2.next
            curr1.next = curr2
            curr2.next = curr1.next

            curr2 = temp
            curr1 = curr1.next
        else :
            curr2 = curr2.next
            curr1 = curr1.next

    return curr1