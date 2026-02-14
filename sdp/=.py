from collections import deque



class Node:
    def __init__(self,key):
        self.key = key
        self.left = None
        self.right = None  #  дясно дете

class BinarySearchTree:
    def __init__(self):
        self.root = None
    def insert(self,key):
        if self.root is None:
            self.root = Node(key)
            return
        current =  self.root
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
    def build_from_preorder(self,preorder_list):# Тук ще получим дърво
        for key in preorder_list:
            self.insert(key)

    def bst(self):
        # А тук обратно стойностите Ако коренът го няма връщаме празен списък
        if not self.root:
            return []
        result = []
        queue = deque([self.root])
        # Отляво премахваме но добавяме в края
        while queue:
            node = queue.popleft()
            result.append(node.key)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        return result

if __name__ == "__main__":
    preorder = [6,4,1,5,9,12,15]
    bst = BinarySearchTree()
    bst.build_from_preorder(preorder)
    result = bst.bst()
    print(result)
