class Node:
    def __init__(self,data):
        self.data = data
        self.right = None
        self.left = None
        self.color = "RED"
        self.parent = None

class RedBlackTree:

    def __init__(self):
        self.size = 0
        self.nil = Node(None)
        self.nil.color = "BLACK"
        self.nil.parent = self.nil  # to avoid edge cases!!!!!!
        self.root = self.nil
    
    def search(self, data):
        temp = self.root
        while temp != self.nil :
            if data == temp.data :
                return temp
            elif data < temp.data :
                temp = temp.left
            else :
                temp = temp.right
        return None
    
    def _create_node(self, data):
        node = Node(data)
        node.left = self.nil
        node.right = self.nil
        node.color = "RED"
        node.parent = self.nil  
        return node

    def _rotate_left(self,x):
        y = x.right
        x.right = y.left
        if y.left != self.nil:      #to avoid corrupting nil (global object)
            y.left.parent = x

        y.parent = x.parent
        if x.parent == self.nil :      #modifiying x's old parent
            self.root = y
        elif x.parent.right == x :
            x.parent.right = y
        else : 
            x.parent.left = y
        
        y.left = x
        x.parent = y
    
    def _rotate_right(self,x):
        y = x.left              
        x.left = y.right
        if y.right != self.nil:
             y.right.parent = x

        y.parent = x.parent
        if x.parent == self.nil:
            self.root = y
        elif x == x.parent.right:
            x.parent.right = y
        else:
             x.parent.left = y

        y.right = x
        x.parent = y

    def insert(self, data):
    
        '''
        if self.search(data) != None :
            return 
            # we might add a condition in the following while loop bec by calling search we consume time automatically
        ''' 
        new_node = self._create_node(data)
        self.size += 1

        if self.root == self.nil :
            self.root = new_node
            self.root.color = "BLACK"
            return
        
        # we must track parents bec in the constructor of rbt we made nil's parent None so,
        # even inside the tree the leaf nodes have nils as their children but these nils don't know their parents
        parent = self.nil
        current = self.root

        while current != self.nil :
            parent = current
            if data == current.data :
                self.size -= 1
                return
            elif data < current.data :
                current = current.left
            else :
                current = current.right

        new_node.parent = parent    
        if data < parent.data:
            parent.left = new_node
        else:
            parent.right = new_node
        
        #balance function..................................................................
        while parent != self.nil and parent.color == "RED" :     #violation

            grand_parent = parent.parent
            if parent == grand_parent.left:
                uncle = grand_parent.right
            else:
                 uncle = grand_parent.left
            
            if uncle.color == "RED":    #color swap
                grand_parent.color = "RED" 
                parent.color = uncle.color = "BLACK"
                new_node = grand_parent
                parent = new_node.parent

            else:   #uncle is black     #rotate
                if parent == grand_parent.right :
                    if new_node == parent.left :       #right-left
                       self._rotate_right(parent)
                       new_node = parent        #we return pointers to there right places
                       parent = new_node.parent
                    #left rotate
                    parent.color = "BLACK"
                    grand_parent.color = "RED"      #we recolor before rotation bec coloring after rot will be harder
                    self._rotate_left(grand_parent)
       
                else :
                    if new_node == parent.right :       #left-right
                        self._rotate_left(parent)
                        new_node = parent        
                        parent = new_node.parent
                    # right rotate
                    parent.color = "BLACK"          
                    grand_parent.color = "RED"
                    self._rotate_right(grand_parent)
            
                break       # because rotation doesn't propagate violation, so no need to keep looping

        self.root.color = "BLACK"
        
    def get_height(self,root = None):
        if root == None :
            root = self.root

        if root == self.nil :
            return -1
        
        left_height = self.get_height(root.left)
        right_height = self.get_height(root.right)
        return 1 + max(left_height , right_height)

    def get_black_height(self,root = None):
        if root == None :
            root = self.root

        if root == self.nil :
            return 1
        
        black_height = self.get_black_height(root.left)    # only one direction bec rbt maintains bh for both sides

        if root.color == "BLACK":
            return 1 + black_height
        else:
            return black_height
        
    def get_size(self):
        return self.size
    
    def print_tree(self, node=None, level=0, prefix="Root: "):
        if node is None:
            node = self.root
        if node != self.nil:
            print(" " * (level * 4) + prefix + node.data + " (" + node.color + ")")
            if node.left != self.nil or node.right != self.nil:
                if node.left != self.nil:
                    self.print_tree(node.left, level + 1, "L--- ")
                if node.right != self.nil:
                     self.print_tree(node.right, level + 1, "R--- ")


'''
rbt = RedBlackTree()

# test inserting
rbt.insert("mango")
rbt.insert("apple")
rbt.insert("banana")
rbt.insert("cherry")
rbt.insert("grape")

# test search
rbt.print_tree()
'''