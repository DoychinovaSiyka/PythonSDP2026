class Node:
    def __init__(self,value):
        self.value = value
        self.prev = None
        self.next = None

class LinkedList:
    def __init__(self):
        # head сочи към първия елемент (начало), tail към последния (край)
        self.head = None
        self.tail = None

    def prepend(self,value):
        node = Node(value)
        if self.head is None:
            # празният списък: новият е и начало,и край
            self.head = self.tail = node
        else:
            # новият става начало непразен
            node.next = self.head     # новият сочи напред към стария първи
            self.head.prev = node   # старият първи сочи назад към новия
            self.head = node        # head сочи към новия (той вече е първи)

    def append(self,value):
        node = Node(value)
        if self.tail is None:
            # празен списък новият е и начало, и край
            self.head = self.tail = node
        else:
            # непразен : новият става край
            node.prev = self.tail    # новият сочи назад към стария последен
            self.tail.next = node     # старият последен сочи напред към новия
            self.tail = node          # tail вече сочи към новия ( той вече е последен)

    def __iter__(self):
        current = self.head  # започваме от началото
        while current is not None:
            yield current.value
            # връщаме стойността на текущия възел
            current = current.next
            # минаваме към следващия възел


l = LinkedList()
l.prepend(9)     #  добавяме 9 в началото -> става първи
l.prepend(10)    # добовяме 10 в началото -> става нов първи
l.prepend(11)    # добовяме 11 в началото -> става нов първи
l.prepend(12)    # добовяме 12 в началото -> става нов първи
l.append(0)    # добовяме 0 в края -> става последен

for  el in l:
    print(el)

# Изход:
# 12
# 11
# 10
# 9
# 0



# result ──► [ 1 ]──►[ 2 ]──►[ 4 ]
# front  ──► [ 5 ]──►[ 7 ]──►[ 9 ]
# head   ──► [ 3 ]──►[ 8 ]──►[ 12 ]
# Виждаш ли?
# Стрелките (result, front, head) сочат към кутийките (възлите).