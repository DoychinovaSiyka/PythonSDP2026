A = [1,3,2,6,4,8,5,6,5]

# 1) Проверка дали стойностите са валидни
def values_are_valid(A):
    for x in A:
        if x < 0 or x > 8 or x != int(x):
            return False
    return True

# 2) Намира възел, който не сочи към никъде (A[i] == i)
def node_that_points_to_none(A):
    for i in range(9):
        if A[i] == i:
            return i
    return None

# 3) Намира възел, към когото никой не сочи
def node_with_no_incoming(A):
    in_degree = [0] * 9
    for i in range(9):
        if A[i] != i:
            in_degree[A[i]] += 1
    for k in range(9):
        if in_degree[k] == 0:
            return k
    return None

# 4) Проверява за цикъл по наивния метод от JS решението
def find_cycle_node(A):
    for start in range(9):
        count_links = 0
        j = A[start]
        while count_links < 9:
            count_links += 1
            if j == A[j]:
                break
            j = A[j]
        if count_links >= 9:
            return j
    return None


# ----------- ИЗВЕЖДАНЕ НА РЕЗУЛТАТИТЕ -----------

# Подусловие 1
if values_are_valid(A):
    print("Стойностите са коректни")
else:
    print("Стойностите не са коректни")

# Подусловие 2
none_node = node_that_points_to_none(A)
if none_node is None:
    print("Няма възел, който да не сочи към никой друг")
else:
    print(f"Възел {none_node} не сочи към никой друг")

# Подусловие 3
incoming = node_with_no_incoming(A)
if incoming is None:
    print("Няма възел, който да не е сочен от друг")
else:
    print(f"Възел {incoming} не е сочен от никой друг")

# Подусловие 4
cycle_node = find_cycle_node(A)
if cycle_node is None:
    print("В графа няма цикъл")
else:
    print(f"В графа има цикъл, включващ възел {cycle_node}")
