
class ListNode(object):
    def __init__(self, x):
        self.val = x
        self.next = None
def main(head,n):
    count = 1
    curr = head
    dist = 0
    while curr:
        curr = curr.next
        dist += 1
    curr = head
    if dist == n:
        return head.next
    while count < (dist - n):
        count = count + 1
        curr = curr.next
    curr.next = curr.next.next
    return head

if __name__ == "__main__":
    print(main(ListNode(1), 1))