class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class LinkedList:# реализира указателя
    def __init__(self):
        self.head = None

    def append(self,data):
        new_node = Node(data)   # обект
        if not self.head:  # ако списъкат е празен началото става новия възел
            self.head = new_node # началото става новия възел
            return
        current = self.head # взимаме текущия указател и обхождаме елементите
        while current.next:
            current = current.next
        current.next = new_node  # след цикъла следващия елемент става новия обект





    def display(self):
        current = self.head   #  взимаме текущия указател
        while current is not None:
            print(current.data,end = " -> ")
            current = current.next
        print("None")

ll = LinkedList()
ll.append(10)
ll.append(20)
ll.append(30)
ll.display()   # 10 -> 20 -> 30 -> None



def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False

        for j in range(n-i-1):
            if arr[j] > arr[j+1]:
                arr[j],arr[j+1] = arr[j+1],arr[j]
                swapped = True
        if not swapped:
            break
    return arr

print(bubble_sort([34,34,99,100]))



def selection_sort(array):
    n = len(arr)
    for i in range(n):
       min_index = i
       for j in range(i+1):
           if arr[j] < arr[min_index]:
               min_index = j
       array[i],arr[min_index] = arr[min_index],array[i]


    return array

print(selection_sort([34,56,100,3445]))