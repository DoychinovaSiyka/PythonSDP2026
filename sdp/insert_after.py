# Какво трябва да прави:
# Вмъква нов възел след даден възел node
#
# Работи коректно в трите случая:
# когато node е в средата
# когато node е последният (трябва да обновиш tail)
# когато списъкът е празен (няма какво да вмъкнеш → решаваш ти как да го обработиш)

class ListNode:  # Тук дефинираме стойността следващия и предишния елемент.Указатели към следващия и предишния елемент
    def __init__(self,val,next =None,prev =None):
        self.val = val
        self.next = next
        self.prev = prev

class LinkedList: # Този клас служи за указателите към начало и край
    def __init__(self):
        self.head = None
        self.tail = None

    def insert_after(self,node,value):
        new_node = ListNode(value)
        if self.head is None:
            # случай 1: празен списък
            # няма какво да вмъкнеш след node,защото няма node
            return
        # node е последният елемент (node == self.tail)
        # Създаваш нов възел Свързваш го след tail Обновяваш tail
        if node is self.tail:
            # случай 2: node е последният
            # свръзвам го след tail
            new_node.prev = self.tail   # новият сочи назад към стария tail
            # старият tail трябва да сочи към новия
            self.tail.next = new_node   # старият tail сочи напред към новия
            self.tail= new_node   # обновяваме tail
            return


        # случай 3: node е в средата
        # 1) Запази стария следващ възел
        old_next = node.next
        # новият възел трябва да сочи напред към old_next
        # новият възел трябва да сочи назад към node

        # 2) Свържи новия възел с двата съседа
        # новият сочи напред към old_next
        # новият сочи назад към node
        new_node.next = old_next
        # 3) Свържи съседите обратно към новия
        #  node.next трябва да стане new_node
        # old_next.prev трябва да стане new_node
        new_node.prev = node
        # новият възел да сочи назад към node

        # Преди:
        # [node] ⇄ [old_next]
        # След тези две линии:
        # [node] ⇄ [new_node] → [old_next]
        # ↑
        # свързан
        node.next = new_node
        old_next.prev = new_node
        return

    # печат напред
    def print_forward(self):
        current = self.head
        while current is not None:
            print(current.val,end = "")
            if current.next is not None:
                print("->" ,end = "")
            current = current.next
        print()

    # Печат назад
    def print_backward(self):
        current = self.tail
        while current is not None:
            print(current.val,end = "")
            if current.prev is not None:
                print("->" ,end = "")
            current = current.prev
        print()


l = LinkedList()

a = ListNode(1)
b = ListNode(2)
c = ListNode(3)

# свързваме ги
a.next = b
b.prev = a
b.next = c
c.prev = b


# Указваме head и tail
l.head = a
l.tail = c
l.insert_after(b,99)
l.print_forward()
print()
l.print_backward()


