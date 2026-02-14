

class Node:
    def __init__(self,item):
        self.key = item
        self.left = None
        self.right = None
        self.par = None


root = Node(5)
root.left = Node(3)
root.left.par = root
root.right = Node(8)
root.right.par = root

root.left.left = Node(1)
root.left.left.par = root.left
root.left.right = Node(4)
root.left.right.par = root.left

root.right.left = Node(7)
root.right.left.par =root.right
root.right.right = Node(10)
root.right.right.par = root.right


# Preorder: корен -> ляво -> дясно
def preorder(v):
    if v is None:
        return
    print(v.key)
    if v.key!= None:
        preorder(v.left)
    if v.right != None:
        preorder(v.right)

# Inorder: ляво -> корен -> дясно

def inOrder(v):
    if v is None:
        return
    inOrder(v.left)
    print(v.key)
    inOrder(v.right)

# PostOrder: ляво -> дясно -> корен

def postOrder(v):
    if v.left != None:
        postOrder(v.left)
    if v.right != None:
            postOrder(v.right)
    print(v.key)

print("Preorder обхождане: ")
preorder(root)
print("\nInorder обхождане: ")
inOrder(root)

print("PostOrder обхождане: ")
postOrder(root)







