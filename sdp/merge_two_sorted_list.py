class ListNode:
    def __init__(self,val = 0,next = None):
        self.val = val   # стойността
        self.next = next    # указатели към съседите


def mergeTwoLists(list1,list2):
    c3 = None     #  Още нямаме нов списък  все още нямаме нито един елемент в новия списък.
    result = None # Началото на списъка е същото като края  (празно) result - указател към началото на новия списък.
    # при първия възел -> и двете сочат към него
    # после c3 се движи, result остава
    # c3 = указател към последния възел -> няма такъв -> None
    # result = указател към първия възел -> няма такъв -> None
    # В  началато няма нито един възел в новия списък.
    # c3 ще се движи напред (ще сочи към последния възел)
    # result трябва да остане на първия възел, за да можеш да върнеш целия списък.
    # Началото на списъка е същото като края - засега няма нищо.


    while list1 and list2:
        if list1.val < list2.val:
            new_node = ListNode(list1.val)
            if c3 is None:
                c3 = new_node # c3 вече сочи към първия възел
                result = c3       # result също сочи към първия възел
            else:
                c3.next = new_node  # c3 ще се движи напред (ще сочи към последния възел)
                c3 = new_node       # result ще остане на първия възел (за да върнеш списъка)
            list1 = list1.next
        else:
            new_node = ListNode(list2.val)
            if c3 is None:
                c3 = new_node
                result = c3
                #  c3 е работният указател - мести се напред
                # result  е коренът - остава на началото
                # Ако използваш само един указател,ще загубиш началото на списъка.
            else:
                c3.next = new_node
                c3 = new_node
            list2 = list2.next

    while list1:
        new_node = ListNode(list1.val) # създаваме нов възел със стойността на текущия елемент
        if c3 is None: # ако новият списък е празен (нямаме начало)
            c3 = new_node  # c3 става първият елемент
            result = c3      #  result пази началото на новия списък
        else:
            c3.next = new_node  # закачаме новия възел след текущия край
            c3 = new_node        # преместваме c3 да сочи към новия края
        list1 = list1.next       # пременовоме към следващия елемент в list1

    return result

# Създаваме първия списък: 1 -> 2 -> 4
l1 = ListNode(1)
l1.next = ListNode(2)
l1.next.next = ListNode(4)

# Създаваме втория  списък: 1 -> 3 -> 4
l2 = ListNode(1)
l2.next = ListNode(3)
l2.next.next = ListNode(4)

# Сливане
merged = mergeTwoLists(l1,l2)

# Печатаме резултата
current = merged
while current:
    print(current.val)
    current = current.next


# result ─┐
#         ▼
#       +-----+     +-----+     +-----+
#       |  1  | ──► |  2  | ──► |  4  |
#       +-----+     +-----+     +-----+
#                               ▲
#                               └── c3
# result винаги сочи към началото
# c3 винаги сочи към края
# в началото и двете са None
# след първия възел → и двете сочат към него
# после c3 се движи напред, result остава на първия възел
