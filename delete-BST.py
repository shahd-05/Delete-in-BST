class Node :
    def __init__(self,value):
        self.value = value
        self.left = None
        self.right = None
    def DeleteNode(self,value):
         if self is None :
             return None  
         if value<self.value:
             if self.left is not None:
                 self.left = self.left.DeleteNode(value)
         elif value > self.value:
             if self.right is not None:
                self.right=self.right.DeleteNode(value)
         else:
             if self.left is None and self.right is None:
                 return None 
             elif self.left is None:
                 return self.right
             elif self.right is None:
                 return self.left
             else :
                 successor=self.right
                 while successor.left is not None:
                     successor = successor.left
                 self.value = successor.value
                 self.right=self.right.DeleteNode(successor.value)
         return self 
    
    
    
    
def inorder(node):
        if node is not None:
            inorder(node.left)
            print(node.value,end=" ")
            inorder(node.right)



root = Node(10)
root.left = Node(5) 
root.right=Node(15)
root.left.left=Node(3)
root.left.right=Node(7)
root.right.left=Node(12)
root.right.right=Node(20)
print("Before deletion : ")
inorder(root)
print("\n")
root.DeleteNode(3)                            
print("After deletion")
inorder(root)
