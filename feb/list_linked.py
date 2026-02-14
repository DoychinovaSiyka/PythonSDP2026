class Node:
    def __init__(self,data):
        self.prev = None
        self.next = None
        self.data = data
class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    # Добаавяме в началото
    def prepend(self,data):
        new_node = Node(data)
        if not self.head:
            self.head = self.tail = new_node
            return
        new_node.next = self.head
        self.head.prev = new_node
        self.head = new_node
    # Добавяне в края
    def append(self,data):
        new_node = Node(data)
        if not self.tail:
            self.head= self.tail = new_node
            return

        new_node.prev = self.tail
        self.tail.next = new_node
        self.tail = new_node

    def print_node(self):
        current = self.head
        while current is not None:
            print(current.data)
            current = current.next


if __name__ == "__main__":
    n = LinkedList()
    n.prepend(9)
    n.prepend(10)
    n.prepend(11)
    n.append(9)

    n.print_node()

