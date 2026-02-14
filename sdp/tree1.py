from collections import deque

class Node:
    def __init__(self,key):
        self.key = key
        self.left = None
        self.right = None
class BinarySearchTree:
    def __init__(self):
        self.root = None
    def insert(self,key):
        if self.root is None:
            self.root = Node(key)
            return
        current = self.root
        while True:
            if key < current.key:
                if current.left is None:
                    current.left = Node(key)
                    return
                current = current.left
            else:
                if current.right is None:
                    current.right = Node(key)
                    return
                current = current.right
    #  Метод за реконструкция
    def build_from_preorder(self,preorder_list):
        for key in preorder_list:
            self.insert(key)






    def bfs(self):
        if not self.root:
            return []
        result =  []
        queue = deque([self.root])
        while queue:
            node = queue.popleft()
            result.append(node.key)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        return result


preorder = [6,4,1,5,9,12,15]
bst = BinarySearchTree()
bst.insert(6)
bst.insert(4)
bst.insert(1)
bst.insert(5)
bst.insert(9)
bst.insert(12)
bst.insert(15)
# Създаваме дърво от preorder
result = bst.bfs()
print(result)


