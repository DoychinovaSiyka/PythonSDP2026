
from l1 import List

class Node:
    def __init__(self,data,next = None):
        self.data = data
        self.next = next

    def __str__(self):
        return f'[{str(self.data)}]'


class LinkedList(List):
    def __init__(self):
        self.__head = None
        self.__last = None
        self.__len  = 0


    def insert(self,index,e):
        node = Node(e)
        if index==0:
            node.next = self.__head
            self.__head = node
        else:
            # търсим възела след който да го вмъкнем
            current = self.__find_node(index - 1)
            node.next = current.next
            current.next = node
        if  index == self.count():
            self.__last = node  # вмъкваме го след края на списъка
        self.__len+= 1

    def get(self,index):
        current = self.__head
        i = index
        while i > 0 and not current is None:  # искаме валиден индекс None не ни върши работа
            current = current.next
            i -= 1
        if i > 0 or current is None:
            raise IndexError('Индексът \'{index}\' е извън границите [0,{self._count()}-1]')
        return current

    def append(self, e):
        node = Node(e)
        if self.__last is  None: # списъкът е празен
            self.__head =  node
            self.__last = node
        else:                      # има поне един елемент
            self.__last.next= node
        self.__last = node
        self.__len+=1

    def remove(self,index):  # O(n)
        if index > self.count() -1:
            raise IndexError('Индексът \'{n}\' е извън границите [0,{self._count()}-1]')

        if index==0: # махаме head имаме поне един елемент
            removed = self.__head.next
            self.__head = self.__head.next
        else:
            # търсим възела след който да го вмъкнем
            current = self.get(index-1)
            removed = current.next
            current.next = current.next.next  # прескачаме елемента един вид преспоследния

        if  index == self.count() - 1:
            self.__last = current  # вмъкваме го след края на списъка последният става текущ
        self.__len-= 1
        return removed
    def slice(self,start,end):
        current = self.get(start)
        slice = LinkedList()
        i = start
        while i< end and current is not None:
            slice.append(current.data)
            current = current.next
        return slice

    def pop(self):  # O(n)
        return self.remove(self.count() -1)

    def reverse(self):
        current = self.__head
        previous = None
        while current is not None:
            next = current.next
            current.next = previous
            previous = current
            current = next
        self.__last = self.__head
        self.__head = previous



    def count(self):
        return self.__len
    def empty(self):
        return self.__len == 0

    def __str__(self):
        result = ''
        current =  self.__head
        while current is not None: # докато има следващ възел
            result+= str(current) + ','
            current = current.next
        return result

    def __len__(self):
        return self.count()


if __name__ == "__main__":
    list1 = LinkedList()
    list1.insert(0,'one')
    list1.insert(0, 'two')
    list1.insert(0, 'three')
    list1.append( 'four')
    list1.append('five')
    list1.append('six')
    # list1.remove(4)
    # list1.remove(4)
    list1.append('seven')

    # print(f'Removed: {list1.remove(0)}')
    print(list1)
    print(list1.slice(2,5))







