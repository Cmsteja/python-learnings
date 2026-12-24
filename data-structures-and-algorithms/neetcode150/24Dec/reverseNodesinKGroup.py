

class ListNode(object):
    def __init__(self, x):
        self.val = x
        self.next = None
def main(head, k):
    node = ListNode(0)
    node.next = head
    head = node
    def reverse(left, right):
        curr_left = left
        next_left = left.next
        while next_left!=right:
            temp = next_left.next
            next_left.next = left
            left = next_left
            next_left = temp
        curr_left.next = right
        return [left,curr_left]
    # return reverse(head, None)[0]
    temp=head
    node= node.next
    while node is not None:
        left = node
        count = 0
        while count<k and node is not None:
            node = node.next
            count += 1
        if count<k:
            break
        right = node
        t = reverse(left, right)
        temp.next = t[0]
        temp =t[1]
    return head.next




if __name__ == "__main__":
    head= ListNode(1)
    head.next = ListNode(2)
    head.next.next = ListNode(3)
    head.next.next.next = ListNode(4)
    head.next.next.next.next = ListNode(5)
    ans = main(head, 3)
    while ans:
        print(ans.val)
        ans = ans.next