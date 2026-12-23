

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def main(list1, list2):
    ans = ListNode(0)
    fin_ans = ans
    while list1 and list2:
        if list1.val < list2.val:
            ans.next = list1
            list1 = list1.next
        else:
            ans.next = list2
            list2 = list2.next
        ans = ans.next
    while list1:
        ans.next = list1
        list1 = list1.next
        ans = ans.next
    while list2:
        ans.next = list2
        list2 = list2.next
        ans = ans.next
    return fin_ans.next


if __name__ == '__main__':
    main()