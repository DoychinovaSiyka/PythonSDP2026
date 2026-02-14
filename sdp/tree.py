
# Дърветата са рекурсивна структура
# какво е root,leaves, subtree ?
# какво е node и какво съдържа ?

# node.val, node.left,node.right
def size(node):
    if node is None:
        return 0
    return 1 + size(node.left) + size(node.right)

# Preorder:  Node > Left > Right
# Inorder: Left > Node > Right
# PostOrder: Left > Right > Node


# [2,1,3,-2,4,2,6]  return 1 + max_depth(node.left) or max_depth(node.right)
# [A,B,C,D,E,F,G]

def max_deep(node):
    if not node:
        return 0

    left = max_deep(node.left)
    right = max_deep(node.right)
    return 1 + max(left,right)


def evaluate(node):
    if not node.right and not node.left:  # ако дървото няма деця тоест е листо връщаме стойността
        return node.val
    left_val = evaluate(node.left)
    right_val = evaluate(node.right)
    if node.val == "+":
        return left_val+ right_val
    if node.val == "*":
        return left_val * right_val

    if node.val == "-":
        return left_val - right_val
    if node.val == "/":
        return left_val / right_val





from collections import deque

q = deque()
while True:
    x = input("Въведете число (или 'stop' за край): ")
    if x.lower() == 'stop':
        break
    try:
        q.append(int(x))
    except ValueError:
        print("Въведи число или 'stop'.")

odd = []
even = []
while q:
    x = q.popleft()
    if x %2 == 0:
        even.append(x)
    else:
        odd.append(x)
print("Четни: ",even)
print("Нечетни: ",odd)