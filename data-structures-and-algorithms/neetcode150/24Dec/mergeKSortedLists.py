
class ListNode(object):
    def __init__(self, x):
        self.val = x
        self.next = None
def main(nodeList):
    ans = []
    for node in nodeList:
        while node:
            ans.append(node.val)
            node = node.next
    ans.sort()
    fin_ans = ListNode(0)
    temp = fin_ans
    for i in ans:
        fin_ans.next = ListNode(i)
        fin_ans = fin_ans.next
    return temp.next

if __name__ == "__main__":
    head1 = ListNode(1)
    head1.next = ListNode(3)
    head1.next.next = ListNode(4)
    head1.next.next.next = ListNode(10)
    head2 = ListNode(2)
    head2.next = ListNode(5)
    head2.next.next = ListNode(18)
    head2.next.next.next = ListNode(20)
    ans = main([head1, head2])
    while ans:
        print(ans.val)
        ans = ans.next