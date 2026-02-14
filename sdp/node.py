
class Node:
    def __init__(self,element = None,next = None,prev = None):
        self.element = element
        self.next = next
        self.prev = prev   # само при двойно свързан списък

class LinkedList:
    def __init__(self,front = None):
        self.front = front
        self._tail = None
        self._size = 0

    # обхождане на свързан списък
    def traverse(self):
        # front е входната точка към списъка.
        # Самият възел е обект от тип Node.
        current = self.front
        while current!= None:
            print(current.element)
            current = current.next
    # Добавяне на възел
    # В началото
    def add_front(self,value):
        new_node = Node(value,self.front)
        if self.front is None:
            self._tail = new_node

        self.front = new_node
        self._size += 1

    # Добавяне в края
    def add_end(self,value):
        new_node = Node(value)
        if self.front is None:
            self.front = new_node
            self._tail = new_node
        else:
            self._tail.next = new_node
            self._tail = new_node
        self._size += 1

    # Взимане на стойност по индекс
    def get(self,index):
        current = self.front
        for _ in range(index):
            current = current.next
        return current.element


    # Вмъкване на елемент на позиция
    def add(self,index,value):
        if index == 0:
            self.add_front(value)
            return

        else:
            current = self.front
            for _ in range(index-1):
                current = current.next
            new_node = Node(value,current.next)
            current.next = new_node
            if new_node.next is None:
                self._tail = new_node
            self._size += 1


        # Премахване на елемент по индекс
    def remove(self,index):
        if index == 0:
            self.front = self.front.next
            if self.front is None:
                self._tail = None
            self._size -= 1
            return
        current = self.front
        for _ in range(index-1):
            current = current.next

        removed = current.next
        current.next = removed.next
        if current.next  is None:
            self._tail = current
        self._size -= 1


    # Добавяне в свързан списък
    def addSorted(self,value):
        # добовяне в началото
        # Ако списъкът е празен или value, трябва да е в началото
        if self.front is None or value <= self.front.element:
            self.add_front(value)
            return

        current = self.front
        while current.next is not None and current.next.element < value:
            current = current.next
        new_node = Node(value, current.next)
        current.next = new_node
        if new_node.next is None:
            self._tail = new_node

        self._size+= 1


ll = LinkedList()
ll.add_front(10)
ll.add_front(5)
ll.add_end(20)
print("Обхождаме: ")
ll.traverse()  # обхождаме

print("\nВзимаме елемент по индекс: ")
print(ll.get(1))  # 10


print("\nДобавяме елемент на индекс: ")
ll.add(1,7)
ll.traverse()
# Очаквано:
# 5
# 7
# 10
# 20

ll.remove(2)  # премахва елемент по индекс
print("\nСлед като сме премахнали елемент на индекс 2: ")
ll.traverse()

print("\nОбхождане на сортиран списък: ")
ll2 = LinkedList()
for x in [10,3,7,1,9]:
    ll2.addSorted(x)

ll2.traverse()

# Очаквано:
# 1
# 3
# 7
# 9
# 10




# result ──► [ 1 ]──►[ 2 ]──►[ 4 ]
# front  ──► [ 5 ]──►[ 7 ]──►[ 9 ]
# head   ──► [ 3 ]──►[ 8 ]──►[ 12 ]
