#BST - Linked List
#question cn be asked : count nodes in leaf node, any subtree,left subtree , right subtree
class Node:
    def __init__(self,value):
        self.left = None
        self.data = value
        self.right = None
 
  
class BST: 
         
    def __init__(self):
        self.root = None
        self.cnt = 0
       
        
    def insert(self,new_node):
        if self.root is None:
            self.root = new_node
        else:
            temp = self.root
            while True : #left subtree
                if new_node.data < temp.data:
                    if temp.left is None :
                        temp.left = new_node
                        return
                    else:
                        temp = temp.left
                        
                else:#right subtree
                    if temp.right is None :
                        temp.right = new_node
                        return
                    else:
                        temp = temp.right
                        
    def del_node(self,rt,val):
        if rt is None:
            return rt
        if val<rt.data:
            rt.left = self.del_node(rt.left,val)
        elif val>rt.data:
            rt.right = self.del_node(rt.right,val)
        else:
            if rt.left is None:#node w right child only
                return rt.right
            if rt.right is None: #Node w left child only
                return rt.left
            #Node has both left and right children
            succ=self.get_successor(rt)
            rt.data=succ.data
            rt.right=self.del_node(rt.right,succ.data)
        return rt

    def get_successor(self,temp):
        temp=temp.right
        while temp is not None and temp.left is not None :
            temp=temp.left
        return temp
                
                        
    def inorder(self,rt):
        if rt is None:
            return
        else :
            self.inorder(rt.left)
            print(rt.data,end=" ")
            self.inorder(rt.right)
            
            
    def count_leaf(self,rt): #count total num of leaf nodes
        if rt is None:
            return
        else :
            self.count_leaf(rt.left)
            if rt.left is not None or rt.right is not None:
                self.cnt +=1
            print(rt.data,end=" ")
            self.count_leaf(rt.right)
            
    def count_nodes(self,rt): #cnt nodes in left subtree
        if rt is None:
            return
        else :
            self.count_nodes(rt.left)
            self.cnt +=1
            self.count_nodes(rt.right)
    
        
            
    def preorder(self,rt):
        if rt is None:
            return
        else :
            print(rt.data,end=" ")
            self.preorder(rt.left)
            self.preorder(rt.right
                          )
    def postorder(self,rt):
        if rt is None:
            return
        else :
            self.postorder(rt.left)
            self.postorder(rt.right)
            print(rt.data,end=" ")
            
    def search(self, key):
        temp = self.root
        while temp:
            if temp.data == key:
                return True
            elif key < temp.data:
                temp = temp.left
            else:
                temp = temp.right
        return False
            
    def maxmin(self,rt):
        if rt is None:
            return
        else:
            temp = rt
            temp2 = rt
            while temp.left:
                temp = temp.left
            print("\n Min : ", temp.data)
            
            while temp2.right:
                temp2 = temp2.right
            print("\n Max : ", temp2.data)
            
            
                
            
            
b1 = BST()
b1.insert(Node(100))
b1.insert(Node(10))
b1.insert(Node(450))
b1.insert(Node(0))
b1.insert(Node(65))
b1.insert(Node(300))

# b1.del_node(b1.root,450)
# print("After deletion :")
# b1.inorder(b1.root)


print("Inorder : ")
b1.inorder(b1.root)

print("\n Preorder : ")
b1.preorder(b1.root)

print("\n Postorder : ")
b1.postorder(b1.root)

b1.maxmin(b1.root)

b1.count_leaf(b1.root)
print("\n total no of leaf nodes : " , b1.cnt)

b1.cnt = 0
b1.count_nodes(b1.root.left)
print("\n total num of nodes in left subtree :",b1.cnt)

if b1.search(50):
    print("\n found the node!")
else:
    print("\nNot found")