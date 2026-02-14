class Node:
    def __init__(self,data=None,next=None,prev=None):
        self.data = data
        self.next = next
        self.prev =prev

class LinkedList:
    def __init__(self):
        self._head = None
        self._tail = None
        self._length = 0

    # Добавяме в края
    def append(self,val):
        new_node = Node(val)
        if self._tail is None: # Ако списъкът е празен
            self._head = self._tail = new_node # началото и краят съвпадат
        else:
            self._tail.next = new_node  # краят на текущия възел сочи напред към новия обект
            new_node.prev = self._tail  # новият възел сочи назад към опашката
            self._tail = new_node     # новият възел сочи към опашката
        self._length+= 1
    def prepend(self,val):
        new_node = Node(val)
        if self._head is None:
            self._head= self._tail = new_node
        else:
            self._head.prev = new_node    #  старият head сочи назад към новия
            new_node.next = self._head     # новият възел сочи напред към стария head
            self._head = new_node          # преместваме head да сочи към новия възел
        self._length+=1

    def _get_node(self,index): # връщаме текущия възел
        if index < 0 or index >= self._length:
            raise IndexError("Извън границата")
        mid = self._length//2
        if index < mid: # Ако индекса е по-малък от средата продължаваме наляво
            # Индексът е във втората половина -> започваме от tail и вървим назад
            current = self._head
            for i in range(index):
                current = current.next
            return current
        else:
            # Индексът е във втората половина -> започваме от  tail и вървим назад
            current = self._tail
            size = self._length
            for i in range(size -1,index,-1): # ако индекса е по- голям от средния тръгваме от края
                current = current.prev
            return current

    def __len__(self):
        return self._length
    def clear(self):
        self._head = None
        self._tail = None
        self._length = 0

    def set(self,index,value):
        node = self._get_node(index)
        node.data = value


    def get(self,index):# имайки възела взимаме елемента на този възел
        node = self._get_node(index)
        return node.data
    def insert(self,val,index):
        if  index >= self._length:
            self.append(val)
            return
        if index <= 0:
            self.prepend(val)
            return

        current_node= self._get_node(index) # взимаме текущия възел
        prev_node = current_node.prev   # предишния възел
        new_node = Node(val)    #  нов възел

        #  вмъкване в средата
        prev_node.next = new_node
        new_node.prev = prev_node
        new_node.next = current_node
        current_node.prev = new_node
        self._length+= 1
    def pop_front(self):
        #  Празен списък
        if self._head is None:
            raise IndexError("Празен списък")

        # Само един елемент
        if self._head == self._tail:
            value = self._head.data
            self._head = None
            self._tail = None
            self._length-= 1
            return value
        # Повече от един елемент
        current = self._head
        value = current.data

        self._head = current.next
        self._head.prev = None
        self._length -= 1
        return value

        return value
    def pop_back(self):
        if self._head is None:
            raise IndexError("Празен списък")

        # Само един елемент
        if self._head == self._tail:
            value = self._head.data
            self._head = None
            self._tail = None
            self._length -= 1
            return value
        # тук просто премахваме последния елемент
        current = self._tail
        value = current.data

        self._tail = self._tail.prev
        self._tail.next = None

        self._length-= 1
        return value

    def remove_at(self,index):
        if index < 0 or index >= self._length:
            raise IndexError("Извън границата")

        # Премахване от началото
        if index == 0:
            return self.pop_front()
        # Премахване от края
        if index == self._length - 1:
            return self.pop_back()

        # Премахване от средата
        current = self._get_node(index)
        prev_node = current.prev
        next_node = current.next

        prev_node.next = next_node
        next_node.prev = prev_node

        value = current.data
        self._length-= 1
        return value






    def __iter__(self):
        current = self._head
        while current is not None:
            yield  current.data
            current = current.next



if __name__ == "__main__":
    l = LinkedList()
    l.append(5)
    l.append(6)
    l.append(7)
    l.append(8)
    l.prepend(4)

    for el in l:
        print(el)
    print()
    get_item = l.get(2)

    print(get_item)
    get_item1 = l.get(3)
    print(get_item1)
    l.insert(99,3)
    print()
    for el in l:
        print(el)

    result= l.pop_front()
    print()
    for el in l:
        print(el)
    print()
    print(result)

    res = l.pop_back()
    print()
    for el in l:
        print(el)
    print()
    print(res)








